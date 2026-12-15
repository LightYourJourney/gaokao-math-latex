"""Regressions for identity and the difference between archive and release."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

from tests.test_export_question_ir import ROOT
from export_question_ir import build_question_ir
from issues import load_issues
from provenance import _provenance_observation


SCIENCE = "gk-2017-regular-national-1-science"
SHANDONG = "gk-2007-regular-shandong-science"
SHANGHAI = "gk-1996-regular-shanghai-arts"
REPO = ROOT.parents[1]


class ProvenanceIntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads((ROOT / "source-manifest.json").read_text(encoding="utf8"))
        cls.papers = {p["paper_id"]: p for p in cls.manifest["papers"]}
        cls.issues = {i["issue_id"]: i for i in load_issues(ROOT / "missing-issues.md")}

    def test_current_provenance_must_belong_to_the_expected_paper(self):
        document = json.loads((ROOT / "2017_全国Ⅰ卷_文科/provenance.json").read_text(encoding="utf8"))
        self.assertNotEqual(document["paper_id"], SCIENCE)
        state, _, _ = _provenance_observation(REPO, self.manifest, self.papers[SCIENCE], document)
        self.assertEqual(state, "invalid")

    def test_blocked_archive_exports_preserve_review_state_and_conflict(self):
        document = build_question_ir(REPO, SHANGHAI)
        self.assertEqual(document["production_state"], "blocked")
        self.assertIn("ISSUE-1143", document["blocking_issue_ids"])
        self.assertEqual(document["questions"][14]["review_status"], "passed")
        self.assertEqual(document["questions"][14]["conflict_status"], "unresolved")
        self.assertIn("ISSUE-1143", document["questions"][14]["issue_ids"])
        self.assertIsNone(document["questions"][14]["official_answer"])

    def test_complete_content_filter_rejects_blocked_paper(self):
        completed = subprocess.run(
            [sys.executable, "-B", str(ROOT / "tools/export_question_ir.py"), SHANGHAI, "--require-complete"],
            capture_output=True, text=True,
        )
        self.assertEqual(completed.returncode, 2)
        self.assertEqual(completed.stdout, "")
        self.assertIn("blocked", completed.stderr)

    def test_shandong_q9_remains_literal_but_is_not_a_verified_answer(self):
        paper = self.papers[SHANDONG]
        self.assertEqual(paper["production_state"], "blocked")
        document = build_question_ir(REPO, SHANDONG)
        row = document["questions"][8]
        self.assertIn("$m<2$ 或 $m>6$", row["body_markdown"])
        self.assertEqual(row["answer_evidence"]["grade"], "U")
        self.assertEqual(row["conflict_status"], "unresolved")
        self.assertEqual(row["issue_ids"], ["ISSUE-1570"])
        issue = self.issues[row["issue_ids"][0]]
        self.assertEqual((issue["paper_id"], issue["question_id"]), (SHANDONG, row["question_id"]))
        self.assertEqual(issue["impact"], "blocks_completion")
        self.assertNotEqual(self.issues["ISSUE-1458"]["paper_id"], SHANDONG)

    def test_shandong_q9_preserves_latex_in_the_derived_explanation(self):
        paper = self.papers[SHANDONG]
        solution = (REPO / paper["source_files"]["solution_body"]).read_text(encoding="utf8")
        q9 = solution.split("### 第 9 题\n", 1)[1].split("### 第 10 题\n", 1)[0]
        self.assertIn(r"\Delta=m^2-4m-12", q9)
        self.assertIn(r"\beta=-\dfrac{\pi}{4}", q9)
        self.assertIn(r"\complement_U", q9)
        self.assertTrue(all(ch == "\n" or ord(ch) >= 32 for ch in q9))

    def test_export_uses_internal_order_instead_of_historic_printed_labels(self):
        document = build_question_ir(REPO, "gk-1985-regular-guangdong-arts")
        self.assertEqual([row["question_number"] for row in document["questions"]], list(range(1, 30)))
        self.assertEqual(document["questions"][10]["printed_label"], "1")
