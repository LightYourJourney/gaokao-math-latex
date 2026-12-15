"""学生版式回归：校勘说明不泄题；PDF 字符不得因宿主字体消失。"""

import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "tools"))

import build_projects


# 实际 PDF 所见的泄题短句，而不是笼统禁止「答案」等题面也会使用的词。
ANSWER_LEAKS = {
    "1986_全国卷_理科": ("给出答案1084",),
    "2003_春季北京理科": ("同一中点，答案B", "答案140、85"),
    "2009_全国Ⅱ卷_文科": ("故本题答案为",),
    "2013_江西卷_理科": ("答案9（B）",),
    "2013_春季上海卷": ("及参考答案7矛盾",),
    "2014_湖南卷_理科": ("唯一对应选项（B）",),
}
TOOLS = ("xelatex", "latexmk", "pdfinfo", "pdftotext", "kpsewhich")


def tex_ready():
    if not all(shutil.which(tool) for tool in TOOLS):
        return False
    result = subprocess.run(
        ["kpsewhich", "--progname=xelatex", "ctexart.cls"],
        capture_output=True, check=False, text=True,
    )
    return bool(result.stdout.strip())


class StudentPDFQualityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not tex_ready():
            message = "XeLaTeX、ctex、latexmk、Poppler 不齐，不能实编 PDF"
            if os.environ.get("GAOKAO_REQUIRE_PDF_TESTS") == "1":
                raise RuntimeError(message)
            raise unittest.SkipTest(message)
        temporary = tempfile.TemporaryDirectory(prefix="gk-student-pdf-")
        cls.addClassCleanup(temporary.cleanup)
        cls.root = Path(temporary.name)
        cls.project = cls.root / "math-gaokao-latex"
        shutil.copytree(PROJECT / "common", cls.project / "common")
        cls.chain = build_projects.resolve_toolchain()

    def build_text(self, name, edition):
        project = self.project / name
        if not project.exists():
            shutil.copytree(PROJECT / name, project, ignore=shutil.ignore_patterns(
                "build", "receipts", ".work",
            ))
        record = build_projects.build_target(
            self.root, name, edition, self.chain,
        )["record"]
        self.assertEqual("succeeded", record["result"], record)
        pdf = self.root / record["pdf"]["path"]
        text = subprocess.run(
            ["pdftotext", "-layout", str(pdf), "-"],
            check=True, capture_output=True, text=True, encoding="utf-8",
        ).stdout
        return record, text

    def test_answer_notes_do_not_reach_student_pdfs(self):
        for paper, snippets in ANSWER_LEAKS.items():
            with self.subTest(paper=paper):
                _, text = self.build_text(paper, "试题版")
                compact = re.sub(r"\s+", "", text)
                self.assertIn("数学·试题版", compact)
                for snippet in snippets:
                    self.assertFalse(snippet in compact, f'试题 PDF 含校勘答案：{snippet}')

    def test_fandol_fallback_keeps_the_original_unicode_characters(self):
        # 不论宿主是否为 macOS，都显式在缺这些字形的 ctex Fandol profile 下回归。
        name = "字形回归"
        project = self.project / name
        project.mkdir()
        (project / "试题版.tex").write_text(
            r"\documentclass[fontset=fandol,zihao=-4,a4paper]{ctexart}" "\n"
            r"\input{../common/preamble}" "\n"
            r"\input{../common/macros}" "\n"
            r"\begin{document}" "\n"
            r"（ⅰ）求值；（ⅱ）证明；⑪ 说明。" "\n\n"
            r"\textbf{（ⅰ）求值；（ⅱ）证明；⑪ 说明。}" "\n"
            r"\end{document}" "\n",
            encoding="utf-8",
        )
        record, text = self.build_text(name, "试题版")
        self.assertEqual([], record["log"]["missing_characters"])
        for character in "ⅰⅱ⑪":
            self.assertEqual(2, text.count(character), text)

    def test_symbols_follow_the_shared_macros_even_from_another_working_directory(self):
        name = "嵌套路径/字形回归"
        project = self.project / name
        project.mkdir(parents=True)
        common = self.project / "common"
        (project / "试题版.tex").write_text(
            r"\documentclass[fontset=fandol,zihao=-4,a4paper]{ctexart}" "\n"
            rf"\input{{{common / 'preamble.tex'}}}" "\n"
            rf"\input{{{common / 'macros.tex'}}}" "\n"
            r"\begin{document}（ⅰ）求值；⑪ 说明。\end{document}" "\n",
            encoding="utf-8",
        )
        record, text = self.build_text(name, "试题版")
        self.assertEqual([], record["log"]["missing_characters"])
        self.assertIn("ⅰ", text)
        self.assertIn("⑪", text)

    def test_selected_long_formulas_stay_inside_the_text_block(self):
        questions = {
            "1981_全国卷理": "附加题10",
            "2005_全国卷Ⅲ_文科": "的通项",
            "2005_全国卷Ⅲ_理科": "的通项",
        }
        for paper, snippet in questions.items():
            for edition in ("试题版", "解析版", "印刷版"):
                with self.subTest(paper=paper, edition=edition):
                    record, text = self.build_text(paper, edition)
                    self.assertIn(snippet, re.sub(r"\s+", "", text))
                    # Overfull 含种类字段，不能把可接受的 Underfull 与外溢混为一谈。
                    warnings = [
                        warning for warning in record["log"]["overfull"]
                        if warning["kind"] == "Overfull"
                    ]
                    self.assertEqual([], warnings)

    def test_shanghai_2015_printable_papers_begin_with_questions(self):
        first_question = {
            "2015_上海卷_文科": "最小正周期",
            "2015_上海卷_理科": "设全集",
        }
        for paper, snippet in first_question.items():
            for edition in ("试题版", "印刷版"):
                with self.subTest(paper=paper, edition=edition):
                    _, text = self.build_text(paper, edition)
                    first_page = re.sub(r"\s+", "", text.split("\f")[0])
                    self.assertTrue(snippet in first_page, f"第 1 页不含首题：{paper}/{edition}")

    def test_national_2_2026_question_labels_survive_every_edition(self):
        for edition in ("试题版", "解析版", "简答版", "印刷版"):
            with self.subTest(edition=edition):
                record, text = self.build_text("2026_全国2卷", edition)
                self.assertEqual([], record["log"]["missing_characters"])
                self.assertGreaterEqual(text.count("ⅰ"), 2)
                self.assertGreaterEqual(text.count("ⅱ"), 2)


if __name__ == "__main__":
    unittest.main()
