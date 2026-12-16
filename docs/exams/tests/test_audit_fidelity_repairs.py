"""Offline checks for the identified 2026-12-15 content regressions.

Source anchors/independent derivations are in reports/2026-12-15-content-fidelity.md.
This test fails if canonical Markdown or its generated TeX regresses; it does not
claim to verify unrelated items or to reproduce the PDF comparison automatically.
"""

import json
import math
import re
import sys
import unittest
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parents[1]
sys.path.insert(0, str(PROJECT / "tools"))

import generate_projects
import solution_sources

PAPERS = {
    paper["paper_id"]: paper
    for paper in json.loads((PROJECT / "source-manifest.json").read_text(encoding="utf-8"))["papers"]
}

SCI08 = "gk-2008-regular-national-2-science"
SCI09 = "gk-2009-regular-national-2-science"
BEIJING = "gk-2025-beijing"


def docs(paper, part):
    return (ROOT / PAPERS[paper]["source_files"][part]).read_text(encoding="utf-8")


def question(paper, n):
    return solution_sources.parse_question_blocks(docs(paper, "questions"))[n - 1].body


def solution(paper, n):
    return solution_sources.parse_question_blocks(docs(paper, "solution_body"), style="heading")[n - 1].body


def point(paper, n, subpart=None):
    entries = solution_sources.parse_answer_points(docs(paper, "answer_key"))[n - 1].answers
    return dict(entries)[subpart].rstrip("。．.")


class AuditFidelityRepairs(unittest.TestCase):
    def test_fixed_source_notation(self):
        # PDF p. 1 printed 511: both log arguments carry radicals.
        for expression in (r"\log_2\sqrt3", r"\log_3\sqrt2"):
            self.assertIn(expression, question(SCI09, 7))
        # PDF p. 1 printed 437, and p. 2 printed 438.
        self.assertIn(r"（C）$(2,5)$\quad（D）$(2,\sqrt5)$", question(SCI08, 9))
        self.assertIn(r"\overrightarrow{ED}=6\overrightarrow{DF}", question(SCI08, 21))

    def test_choice_conclusions_agree_with_their_option_order(self):
        cases = {
            SCI08: {2: "A", 4: "C", 6: "D", 7: "B", 10: "C", 11: "A"},
            SCI09: {3: "D", 7: "A", 11: "A"},
            "gk-1999-regular-national-arts": {11: "B"},
            "gk-1999-regular-national-science": {11: "B"},
            "gk-2003-regular-national-old-arts": {11: "C"},
            "gk-2006-regular-national-1-arts": {8: "B"},
            "gk-2008-regular-national-1-arts": {11: "B", 12: "B"},
            "gk-2012-regular-national-outline-science": {8: "C"},
            "gk-2014-regular-fujian-arts": {6: "D"},
        }
        for paper, items in cases.items():
            for n, option in items.items():
                with self.subTest(paper=paper, question=n):
                    self.assertEqual(point(paper, n), option)
                    self.assertRegex(solution(paper, n), rf"选\s*{option}[。．.]")
            # The prose answer key and explicitly printed shortcut row must agree.
            answer_key = docs(paper, "answer_key")
            table = re.search(r"(?m)^\|\s*答案\s*\|([^\n]+)", answer_key)
            self.assertIsNotNone(table, paper)
            values = table[1].strip("|").split("|")
            for n, option in items.items():
                with self.subTest(paper=paper, question=n, source="summary"):
                    self.assertEqual(values[n - 1].strip(), option)

    def test_stratified_sampling_matches_enumerated_distribution(self):
        counts = Counter(
            int(i < 6) + int(j < 6) + int(k < 2)
            for i, j in combinations(range(10), 2)
            for k in range(5)
        )
        total = sum(counts.values())
        self.assertEqual(total, math.comb(10, 2) * 5)
        answer = point(SCI09, 20, 3)
        derivation = solution(SCI09, 20)
        for k in range(4):
            value = Fraction(counts[k], total)
            needle = rf"\Pr(\xi={k})=\frac{{{value.numerator}}}{{{value.denominator}}}"
            self.assertIn(needle, answer.replace(r"\dfrac", r"\frac"))
            self.assertIn(rf"\frac{{{value.numerator}}}{{{value.denominator}}}", derivation)
        expected = sum(Fraction(k * count, total) for k, count in counts.items())
        fraction = rf"\frac{{{expected.numerator}}}{{{expected.denominator}}}"
        self.assertIn(r"\mathbb E\xi=" + fraction, answer.replace(r"\dfrac", r"\frac"))
        self.assertRegex(derivation, re.escape(r"\mathbb E\xi") + r"[^\n]*=" + re.escape(fraction))

    def test_fill_in_answers_and_non_defining_prism_condition(self):
        self.assertEqual(point(SCI09, 15), r"$8\pi$")
        self.assertIn("体对角线", point(SCI08, 16))
        self.assertNotIn("侧面分别为平行四边形", point(SCI08, 16))
        self.assertIn("体对角线", solution(SCI08, 16))
        # One half: prism across 8 units plus two tetrahedra of heights 3/2 and 2.
        triangle = Fraction(4 * 3, 2 * 2)
        volume = 2 * (8 * triangle + Fraction(8, 3) * Fraction(3, 2) + Fraction(2, 3) * triangle)
        self.assertEqual(point(BEIJING, 14), f"${volume}$")
        self.assertEqual(point(BEIJING, 15), "②③")
        summary = docs(BEIJING, "answer_key")
        self.assertIn(f"| ${volume}$ | ②③ |", summary)
        self.assertIn("0=1", solution(BEIJING, 15))

    def test_beijing_2025_figure_retains_source_edges(self):
        figure = (PROJECT / PAPERS[BEIJING]["project_dir"] / "figures"
                  / "f2025_beijing_q14_polyhedron.tex").read_text(encoding="utf-8")
        self.assertIn("(R)--(S)--(E)", figure)
        self.assertIn("(S)--(T)", figure)
        self.assertIn("(B)--(S)", figure)
        self.assertNotIn(r"\draw[dashed] (S)--(E)", figure)

    def test_generated_artifacts_match_canonical_sources_for_repaired_papers(self):
        changed = (
            SCI08, SCI09, BEIJING, "gk-1999-regular-national-arts",
            "gk-1999-regular-national-science", "gk-2003-regular-national-old-arts",
            "gk-2006-regular-national-1-arts", "gk-2008-regular-national-1-arts",
            "gk-2012-regular-national-outline-science", "gk-2014-regular-fujian-arts",
        )
        for paper in changed:
            with self.subTest(paper=paper):
                source = generate_projects.paper_sources(PAPERS[paper])
                result = generate_projects.generate_project(ROOT, source)
                self.assertEqual(generate_projects.validate_project_result(source, result), ())
                for path, data in result.targets.items():
                    self.assertEqual((ROOT / path).read_bytes(), data, path)
                markdown = solution_sources.check_paper(ROOT, solution_sources._paper_sources(PAPERS[paper]))
                self.assertTrue(markdown["ok"], markdown["problems"])


if __name__ == "__main__":
    unittest.main()
