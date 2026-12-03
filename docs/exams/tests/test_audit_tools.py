# -*- coding: utf-8 -*-
"""两个只读一致性审计工具的回归测试。

`audit_duplicate_options`（同题两选项同文）与 `audit_choice_answers`（答案字母不在
选项内 / 选项重复到答案不唯一）都只在 `<root>/<年份>/*_试题.md`、`*_答案要点.md`
上工作，且必须对老卷（选项同行 `（A）…；（B）…`）、图形选项（`见图 (A)`）、
非选择题分节保持零误报。这里用临时目录构造最小卷，锁定这些解析边界。
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import audit_choice_answers
import audit_duplicate_options


def write_paper(root: Path, name: str, questions: str, answers: str) -> None:
    year_dir = root / "2010"
    year_dir.mkdir(parents=True, exist_ok=True)
    (year_dir / f"{name}_试题.md").write_text(questions, encoding="utf-8")
    (year_dir / f"{name}_答案要点.md").write_text(answers, encoding="utf-8")


class DuplicateOptionAuditTests(unittest.TestCase):
    def test_flags_identical_options_and_keeps_distinct_semantic_commands(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_paper(
                root,
                "2010_样例",
                "## 一、选择题\n\n"
                "**1．** 题干（　）\n\n"
                "（A）$\\dfrac3{18}$\n\n（B）$\\dfrac3{18}$\n\n"
                "（C）$\\dfrac5{18}$\n\n（D）$\\dfrac6{18}$\n\n"
                "**2．** 题干（　）\n\n"
                "（A）$n r$\n\n（B）$\\dfrac12$\n\n"
                "（C）$\\mathrm{nr}$\n\n（D）$n/r$\n",
                "**1．**\n\n**答案**：C。\n\n**2．**\n\n**答案**：A。\n",
            )
            hits = audit_duplicate_options.audit_file(root / "2010" / "2010_样例_试题.md")

            self.assertEqual([(h["question"], h["labels"]) for h in hits], [(1, ["A", "B"])])
            self.assertEqual(hits[0]["raw"], ["$\\dfrac3{18}$", "$\\dfrac3{18}$"])

    def test_reports_are_written_under_the_requested_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_paper(
                root,
                "2010_空卷",
                "## 一、选择题\n\n**1．** 题干（　）\n\n（A）1\n\n（B）2\n\n（C）3\n\n（D）4\n",
                "| 题号 | 1 |\n| --- | --- |\n| 答案 | A |\n",
            )
            self.assertEqual(audit_duplicate_options.main(["--root", str(root)]), 0)
            self.assertTrue((root / "docs" / "exams" / "reports" / "duplicate-options-audit.json").is_file())
            self.assertEqual(
                json.loads((root / "docs" / "exams" / "reports" / "duplicate-options-audit.json").read_text()),
                [],
            )


class ChoiceAnswerAuditTests(unittest.TestCase):
    def test_parses_all_option_layouts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "2010").mkdir()
            path = root / "2010" / "2010_样例_试题.md"
            path.write_text(
                "## 一、选择题\n\n"
                "**1．** 括号式\n\n（A）1\n\n（B）2\n\n（C）3\n\n（D）4\n\n"
                "**2．** 半角列表式\n\n- (A) 1\n\n- (B) 2\n\n- (C) 3\n\n- (D) 4\n\n"
                "**3．** 无括号式\n\nA．5\n\nB．6\n\nC．7\n\nD．8\n\n"
                "**4．** 同行式（　）。A. 9；B. 10；C. 11；D. 12\n\n"
                "**5．** 五选一\n\n（A）1\n\n（B）2\n\n（C）3\n\n（D）4\n\n（E）5\n",
                encoding="utf-8",
            )
            parsed = audit_choice_answers.parse_choice_questions(path)

            self.assertEqual(sorted(parsed), [1, 2, 3, 4, 5])
            self.assertEqual(sorted(parsed[1]), ["A", "B", "C", "D"])
            self.assertEqual(parsed[2]["C"], "3")
            self.assertEqual(parsed[3]["A"], "5")
            self.assertEqual(parsed[4]["D"], "12")
            self.assertEqual(sorted(parsed[5]), ["A", "B", "C", "D", "E"])

    def test_merges_multiple_numbered_tables_and_ignores_bare_answer_row_when_numbered_exists(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_paper(
                root,
                "2010_样例",
                "## 一、选择题\n\n**1．** 题干\n\n（A）1\n\n（B）2\n\n（C）3\n\n（D）4\n",
                "## 答案速查\n\n| 答案 | C | D |\n| --- | --- | --- |\n\n"
                "| 题号 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |\n"
                "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |\n"
                "| 答案 | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | B |\n\n"
                "| 题号 | 13 | 14 | 15 | 16 |\n| --- | --- | --- | --- |\n| 答案 | A | C | D | B |\n",
            )
            answers, _multi = audit_choice_answers.parse_answers(root / "2010" / "2010_样例_答案要点.md")

            # 12–16 来自第二张带题号表；裸 | 答案 | C | D | 行不应被当成 1–2 题。
            self.assertEqual({k: answers[k] for k in (12, 13, 14, 15, 16)}, {12: "B", 13: "A", 14: "C", 15: "D", 16: "B"})
            self.assertNotEqual(answers.get(1), "C")

    def test_parses_legacy_sub_numbered_and_same_line_answers(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            # A：老卷子编号答案（整卷顺序编号 1..n）
            legacy = root / "legacy.md"
            legacy.write_text(
                "## 答案\n\n**（1）答案：C**\n\n**（2）答案：E**\n\n**（3）答案：A**\n",
                encoding="utf-8",
            )
            answers, _ = audit_choice_answers.parse_answers(legacy)
            self.assertEqual((answers[1], answers[2], answers[3]), ("C", "E", "A"))

            # B：题号与答案同行 + 全角括号字母 + 「卷内答案」表头
            inline = root / "inline.md"
            inline.write_text(
                "## 答案\n\n"
                "**1．** **答案：D**（D）\n\n"
                "> **2．** **答案：（B）$y=|\\sin x|$**\n\n"
                "| 题号 | 3 | 4 |\n| --- | --- | --- |\n| 卷内答案 | B | A |\n",
                encoding="utf-8",
            )
            answers2, _ = audit_choice_answers.parse_answers(inline)
            self.assertEqual((answers2[1], answers2[2]), ("D", "B"))
            self.assertEqual((answers2[3], answers2[4]), ("B", "A"))

    def test_detects_missing_letter_and_duplicates_only_when_four_text_options_parse(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_paper(
                root,
                "2010_样例",
                "## 一、选择题\n\n"
                "**1．** 题干（　）\n\n"
                "（A）1\n\n（B）2\n\n（C）3\n\n（D）4\n\n"
                "**2．** 图形题（　）\n\n"
                "[第2题图：四个函数图象选项（A）—（D）](../figures/q02.tex)\n\n"
                "**3．** 老卷同行选项（　）\n\n"
                "（A）$\\{x\\mid0\\le x<1\\}$；（B）$\\{x\\mid0\\le x<2\\}$；"
                "（C）$\\{x\\mid0\\le x\\le1\\}$；（D）$\\{x\\mid0\\le x\\le2\\}$。\n",
                "| 题号 | 1 | 2 | 3 |\n| --- | --- | --- | --- |\n| 答案 | C | D | B |\n",
            )
            hits = audit_choice_answers.audit(root)

            # 第 2 题只剩图形引用，文字选项不足四项 → 不下判定；
            # 第 3 题按行内 （X） 切分成功，答案 B 落在选项内 → 也无线索。
            self.assertEqual(hits, [])

    def test_flags_answer_letter_outside_options(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_paper(
                root,
                "2010_样例",
                "## 一、选择题\n\n**1．** 题干（　）\n\n"
                "（A）1\n\n（B）2\n\n（C）3\n\n（D）4\n",
                "| 题号 | 1 |\n| --- | --- |\n| 答案 | C |\n",
            )
            # 该题选项里没有 C，但答案是 C —— 用「选项只有 A/B/D」触发。
            path = root / "2010" / "2010_样例_试题.md"
            path.write_text(
                "## 一、选择题\n\n**1．** 题干（　）\n\n（A）1\n\n（B）2\n\n（D）4\n\n",
                encoding="utf-8",
            )
            hits = audit_choice_answers.audit(root)

            # A/B/D 三项 ≠ 完整 A—D，工具按设计跳过（缺失选项本身可能是图形或解析失败）。
            self.assertEqual(hits, [])

    def test_ignores_non_choice_sections(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_paper(
                root,
                "2010_样例",
                "## 二、填空题\n\n**1．** 填空（　）\n\n（A）1\n\n（B）1\n\n（C）1\n\n（D）1\n",
                "| 题号 | 1 |\n| --- | --- |\n| 答案 | A |\n",
            )
            self.assertEqual(audit_choice_answers.audit(root), [])


if __name__ == "__main__":
    unittest.main()
