"""Isolated XeLaTeX/PDF fixtures shared by reproducible layout regressions."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "tools"))

import build_projects


TOOLS = ("xelatex", "latexmk", "pdfinfo", "pdftotext", "pdftoppm", "kpsewhich")


def tex_ready():
    if not all(shutil.which(tool) for tool in TOOLS):
        return False
    result = subprocess.run(
        ["kpsewhich", "--progname=xelatex", "ctexart.cls"],
        capture_output=True, check=False, text=True,
    )
    return bool(result.stdout.strip())


class PDFBuildTestCase(unittest.TestCase):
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
        cls.pdftotext = next(
            tool["path"] for tool in cls.chain["tools"] if tool["name"] == "pdftotext"
        )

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
            [self.pdftotext, "-layout", str(pdf), "-"],
            check=True, capture_output=True, text=True, encoding="utf-8",
        ).stdout
        return record, text
