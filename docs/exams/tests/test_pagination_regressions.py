"""真实构建 PDF 的局部分页回归，不依赖工作树中未提交的发布物。"""

import re
import unicodedata
import unittest

if __package__:
    from .pdf_build_fixture import PDFBuildTestCase
else:
    from pdf_build_fixture import PDFBuildTestCase


def text_lines(text):
    """逐页保留行与页边界，仅归一化 PDF 提取的字间距和全半角。"""
    return [
        [
            re.sub(r"\s+", "", unicodedata.normalize("NFKC", line))
            for line in page.splitlines() if line.strip()
        ]
        for page in text.split("\f") if page.strip()
    ]


class PublishedPaginationRegressionTests(PDFBuildTestCase):
    def pages(self, paper, edition):
        _, text = self.build_text(paper, edition)
        return text_lines(text)

    def page_with_heading(self, pages, heading):
        matches = [
            index for index, lines in enumerate(pages)
            if any(line.startswith(heading) for line in lines)
        ]
        self.assertEqual(1, len(matches), f"未找到唯一题目标题：{heading}")
        return matches[0]

    def test_2016_national_i_science_q9_solution_heading_is_not_orphaned(self):
        pages = self.pages("2016_全国Ⅰ卷_理科", "解析版")
        q9 = self.page_with_heading(pages, "第9题")
        q10 = self.page_with_heading(pages, "第10题")
        self.assertLessEqual(q9, q10)

        # 只在第 9 题选项结束到第 10 题题头之间找解析；两题可能共用一页。
        scoped = [
            (index, line)
            for index in range(q9, q10 + 1)
            for line in pages[index]
        ]
        options_end = next((i for i, (_, line) in enumerate(scoped) if "(D)y=5x" in line), None)
        self.assertIsNotNone(options_end, "第 9 题选项 D 未提取")
        next_question = next(
            i for i, (_, line) in enumerate(scoped) if line.startswith("第10题")
        )
        section = scoped[options_end + 1:next_question]
        headings = [i for i, (_, line) in enumerate(section) if line == "解析"]
        proofs = [i for i, (_, line) in enumerate(section) if "流程图先执行" in line]
        self.assertEqual(1, len(headings))
        self.assertEqual(1, len(proofs))
        self.assertLess(headings[0], proofs[0])
        self.assertEqual(section[headings[0]][0], section[proofs[0]][0])

    def test_2017_arts_q23_solution_and_answer_boxes_share_a_page(self):
        pages = self.pages("2017_全国Ⅰ卷_文科", "解析版")
        q23 = self.page_with_heading(pages, "第23题(10分,不等式选讲)")
        page = "".join(pages[q23])
        self.assertIn("分三段去绝对值", page)
        self.assertIn("答案(1)", page)
        self.assertIn("答案(2):−1≤a≤1", page)

    def test_2018_arts_cancelled_questions_share_a_page_in_each_edition(self):
        for edition in ("试题版", "简答版", "解析版"):
            with self.subTest(edition=edition):
                pages = self.pages("2018_全国Ⅰ卷_文科", edition)
                q22 = self.page_with_heading(pages, "22.(10分)")
                q23 = self.page_with_heading(pages, "23.(10分)")
                self.assertEqual(q22, q23)


if __name__ == "__main__":
    unittest.main()
