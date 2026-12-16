#!/usr/bin/env python3
"""Validate repository evidence without pretending to validate local PDF artifacts."""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping, Optional

import build_projects as build
import cli_common
import generate_projects
import issues
import make_editions
import provenance
import review_receipts as review
import source_manifest
from manifest import load_manifest
from status import derive_content_outcome, derive_status, facts_without_report, reconcile_batch_status


# A newly registered paper need not have generated TeX or review records yet. Existing
# evidence, or a cached state claiming those steps are done, is always checked.
_EARLY_STATES = {
    "legacy_unverified", "planned", "source_ready", "transcription_draft",
    "questions_verified", "answers_draft", "answers_verified",
}
_CLOSED = {"closed", "closed_with_blockers"}


@dataclass
class CheckoutEvidence:
    root: Path
    manifest: Mapping[str, Any]
    issue_records: list
    builds: dict
    reviews: dict
    batches: dict[str, str]
    source_problems: list[str]
    pending: list[str]
    papers: int

    def summary(self, require_final: bool = False) -> dict:
        code = (
            "INVALID" if self.source_problems
            else "REVALIDATION_REQUIRED" if self.pending else "SOURCE_CHECKED"
        )
        return {
            "code": code,
            "mode": "source-only",
            "local_artifacts_verified": False,
            "accepted": code == "SOURCE_CHECKED" or (
                code == "REVALIDATION_REQUIRED" and not require_final
            ),
            "papers": self.papers,
            "batches": self.batches,
            "counts": dict(Counter(self.batches.values())),
            "problems": self.source_problems,
            "pending": self.pending,
        }


def _recorded_paths(root: Path, paper: Mapping[str, Any], receipt: Mapping[str, Any]) -> None:
    """A formal receipt must describe this paper's four formal targets, never smoke."""
    prefix = f"{build.PROJECT_RELATIVE}/{paper['project_dir']}"
    for item in receipt["editions"]:
        shell = f"{prefix}/{item['edition']}.tex"
        output = f"{prefix}/{build.BUILD_DIR_NAME}/{item['edition']}.pdf"
        for actual, expected in (
            (item["source"], shell),
            (item["pdf"]["path"] if item["pdf"] else output, output),
        ):
            if cli_common.git_worktree_path(root, actual) != cli_common.git_worktree_path(root, expected):
                raise build.BuildError(f"build 回执的版本路径不属于本卷：{actual}")


def _report_is_current(
    result: CheckoutEvidence, batch: Mapping[str, Any], observed: Mapping[str, Mapping[str, Any]]
) -> None:
    """Re-derive the recorded batch verdict in memory, without asserting a local release."""
    manifest = result.manifest
    ids = batch["paper_ids"]
    facts = {
        paper_id: build.merge_facts(paper_id, observed[paper_id], "succeeded", "current")
        for paper_id in ids
    }
    outcomes = {
        paper_id: derive_content_outcome(facts_without_report(facts[paper_id]))
        for paper_id in ids
    }
    if set(outcomes.values()) - {"eligible_complete", "eligible_blocked"}:
        raise review.ReviewError("当前仓库证据不足以复用已关闭批次的报告")
    payload = review._report_payload(
        manifest, batch["batch_id"], ids, result.builds, result.reviews,
        outcomes, result.issue_records,
    )
    text = (result.root / review.report_target(batch["batch_id"])).read_text(encoding="utf-8")
    review.verify_batch_report(text, payload)
    for paper_id in ids:
        facts[paper_id]["batch_report_valid"] = True
        paper = build._paper(manifest, paper_id)
        if paper["production_state"] != derive_status(facts[paper_id]):
            raise review.ReviewError(f"{paper_id}: 登记状态与仓库内证据不一致")
    if batch["status"] != reconcile_batch_status(facts):
        raise review.ReviewError("登记批次状态与仓库内证据不一致")


def check_checkout(
    manifest_path: Path, issues_path: Path, batch_id: Optional[str] = None,
) -> CheckoutEvidence:
    """Check source/receipt structure and separately report artifact revalidation debt."""
    manifest_path, issues_path = Path(manifest_path).resolve(), Path(issues_path).resolve()
    root = cli_common.repository_root(manifest_path.parent)
    build._require_state_target(root, manifest_path, build.MANIFEST_TARGET, "--manifest")
    build._require_state_target(root, issues_path, build.ISSUES_TARGET, "--issues")
    manifest = load_manifest(manifest_path)
    source_manifest.validate_manifest_document(manifest_path, manifest)
    batches = {batch["batch_id"]: batch for batch in manifest["batches"]}
    selected = tuple(batches) if batch_id is None else (batch_id,)
    if not selected or any(item not in batches for item in selected):
        raise build.BuildError(f"没有可核对的批次：{batch_id}")
    ids = [paper_id for item in selected for paper_id in batches[item]["paper_ids"]]
    if not ids:
        raise build.BuildError("所选批次没有试卷")
    if batch_id is None and set(ids) != {paper["paper_id"] for paper in manifest["papers"]}:
        raise build.BuildError("批次未覆盖全部试卷")
    ledger = issues.load_issues(issues_path)
    result = CheckoutEvidence(root, manifest, ledger, {}, {}, {}, [], [], len(ids))
    try:
        source_manifest.validate_figure_occurrences(
            dict(manifest, papers=[build._paper(manifest, i) for i in ids]), root
        )
    except (ValueError, OSError) as error:
        result.source_problems.append(f"题图登记：{error}")
    expected_index = generate_projects.project_index_bytes(manifest)
    templates = make_editions.load_templates(root)
    digest = build.verification_digester()
    observed = provenance.load_provenance_facts(
        root, manifest, ids, issue_records=ledger,
        artifacts_state=lambda r, m, p: provenance.default_artifacts_state(
            r, m, p, expected_index_bytes=expected_index, templates=templates
        ),
        review_state=lambda *_: ("missing", "stale"),
        batch_report_valid=lambda *_: False,
    )

    for item in selected:
        batch = batches[item]
        errors: list[str] = []
        pending: list[str] = []
        if batch["status"] not in _CLOSED:
            pending.append(f"登记批次状态 {batch['status']}，尚未关闭")
        for paper_id in batch["paper_ids"]:
            paper = build._paper(manifest, paper_id)
            build_path = root / build.build_receipt_path(paper)
            review_path = root / review.review_receipt_path(paper)
            evidence_expected = (
                batch["status"] in _CLOSED
                or paper["production_state"] not in _EARLY_STATES
                or build_path.is_file()
            )
            for key, label in (("provenance", "逐题来源"), ("artifacts", "生成物")):
                state = observed[paper_id][key]
                if state != "current" and (state != "missing" or evidence_expected):
                    errors.append(f"{paper_id}: {label} {state}")
            try:
                b = (build.load_receipt(build_path, expected_paper_id=paper_id)
                     if build_path.is_file() else None)
                r = review.load_review(review_path) if review_path.is_file() else None
                if b is not None:
                    result.builds[paper_id] = b
                    _recorded_paths(root, paper, b)
                if r is not None:
                    result.reviews[paper_id] = r
                    if r["paper_id"] != paper_id or r["batch_id"] != item:
                        raise review.ReviewError("review 回执的卷或批次身份不符")
            except (build.BuildError, review.ReviewError, OSError) as error:
                errors.append(f"{paper_id}: {error}")
                continue
            if b is None or r is None:
                pending.append(f"{paper_id}: 缺 build 或 review 回执")
                continue
            if b["status"] != "succeeded" or r["status"] != "passed":
                pending.append(f"{paper_id}: build={b['status']}，review={r['status']}")
                continue
            stale, binding = review.is_stale(
                b, r, review.visual_fingerprint(b["toolchain_fingerprint"])
            )
            if stale:
                errors.append(f"{paper_id}: 回执之间的绑定不符（{'；'.join(binding)}）")
                continue
            current, why = build.receipt_source_currency(root, manifest, b, digest=digest)
            if not current:
                pending.append(f"{paper_id}: 历史构建输入已变化（{'；'.join(why)}）")
            observed[paper_id].update(review="passed", review_currency="current")
        if not errors and not pending:
            try:
                _report_is_current(result, batch, observed)
            except (ValueError, OSError) as error:
                pending.append(f"历史批次报告需复核：{error}")

        result.source_problems.extend(f"{item}: {error}" for error in errors)
        result.pending.extend(f"{item}: {reason}" for reason in pending)
        result.batches[item] = (
            "INVALID" if errors else "REVALIDATION_REQUIRED" if pending
            else "RECORDED_FINALIZED"
        )
    return result
