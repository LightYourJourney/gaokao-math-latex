"""Portable source-only gate must never substitute for exact artifact validation."""
import copy
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "tools"))

import build_projects
import checkout_evidence
import test_build_projects


class CheckoutEvidenceTests(unittest.TestCase):
    def test_real_checkout_batch_needs_neither_original_pdfs_nor_local_tex(self):
        exams = HERE.parent
        with patch.object(build_projects, "resolve_toolchain", side_effect=AssertionError):
            evidence = checkout_evidence.check_checkout(
                exams / "source-manifest.json", exams / "missing-issues.md", "phase6-b70"
            )
        summary = evidence.summary()
        self.assertEqual(summary["mode"], "source-only")
        self.assertFalse(summary["local_artifacts_verified"])
        self.assertTrue(summary["accepted"], summary["problems"])
        self.assertGreater(summary["papers"], 0)

    def test_revalidation_requirement_is_distinct_from_integrity_failure(self):
        evidence = checkout_evidence.CheckoutEvidence(
            HERE, {}, [], {}, {}, {"batch": "REVALIDATION_REQUIRED"},
            [], ["historic source hash changed"], 1,
        )
        self.assertEqual(evidence.summary()["code"], "REVALIDATION_REQUIRED")
        self.assertTrue(evidence.summary()["accepted"])
        self.assertFalse(evidence.summary(require_final=True)["accepted"])
        evidence.source_problems.append("generation drift")
        self.assertEqual(evidence.summary()["code"], "INVALID")
        self.assertFalse(evidence.summary()["accepted"])

    def test_exact_artifact_check_still_requires_pdf_but_source_check_does_not(self):
        fixture = test_build_projects.RepositoryFixture()
        self.addCleanup(fixture.cleanup)
        receipt = fixture.build()
        pdf = fixture.path(receipt["editions"][0]["pdf"]["path"])
        pdf.unlink()
        manifest = fixture.manifest()
        current, reasons = build_projects.receipt_source_currency(fixture.root, manifest, receipt)
        self.assertTrue(current, reasons)
        current, reasons = build_projects.receipt_currency(
            fixture.root, manifest, receipt, toolchain=fixture.toolchain()
        )
        self.assertFalse(current)
        self.assertTrue(any("PDF 缺失" in reason for reason in reasons), reasons)

    def test_invalid_receipt_tree_digest_cannot_appear_as_checkout_evidence(self):
        fixture = test_build_projects.RepositoryFixture()
        self.addCleanup(fixture.cleanup)
        receipt = copy.deepcopy(fixture.build())
        receipt["dependency_tree"]["files"][0]["sha256"] = "0" * 64
        with self.assertRaisesRegex(build_projects.BuildError, "摘要"):
            build_projects.validate_receipt(receipt)
