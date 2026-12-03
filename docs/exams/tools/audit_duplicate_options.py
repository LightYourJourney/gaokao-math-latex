#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""audit_duplicate_options.py —— 只读审计「同一题内两个选项文字完全相同」的源缺陷。

背景：2010 天津文 Q10（ISSUE-1523 同批）与另若干卷曾出现原卷两个选项印成同一
内容（如 (A)(B) 都是 3/18），导致选择题没有唯一正确项。2010 北京理 Q3 则是
图稿把两个选项画成同一缺口，属于「选项重复」的图形版。两类都使「答案唯一」失效。

本工具不写任何生成物，只读各卷 `_试题.md`，把每道选择题的 (A)—(D) 文本规范化
（去空白、统一全/半角括号、把 \\dfrac/\\frac 等命令折叠为同一记号）后比对：
- `exact`：两个选项规范化后完全相等（如两处都印 3/18）；
- `awkward`：仅标点/命令写法不同而语义等价（人工复核用，不自动判错）。

输出 `reports/duplicate-options-audit.{md,json}`。命中不必然是错误（个别题为
「以上都不对」类），须回去逐条对照原页；工具只负责把候选缩到可复核范围。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

OPTION = re.compile(r"^（([A-D])）\s*(.*)$")
QUESTION = re.compile(r"^\*\*(\d+)．\*\*")
FRAC = re.compile(r"\\d?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}")
SPACES = re.compile(r"\s+")


def normalize(text: str) -> str:
    text = FRAC.sub(r"(\1)/(\2)", text)
    text = text.replace("（", "(").replace("）", ")")
    text = text.replace("，", ",").replace("．", ".")
    text = text.replace("\\left", "").replace("\\right", "")
    text = SPACES.sub("", text)
    # 只剥「纯排版」命令，不剥语义命令（\\dfrac/\\frac 已折叠为 /，\\mathrm/\\boldsymbol
    # 保留，避免把 nr 与 n/r、或不同字母的公式误并成同一选项）。
    text = text.replace("\\,", "").replace("\\;", "").replace("\\!", "")
    return text


def audit_file(path: Path) -> list[dict]:
    hits: list[dict] = []
    question: int | None = None
    options: dict[str, str] = {}
    raw: dict[str, str] = {}

    def flush() -> None:
        nonlocal options, raw
        seen: dict[str, list[str]] = {}
        for label, norm in options.items():
            seen.setdefault(norm, []).append(label)
        for norm, labels in seen.items():
            if len(labels) > 1 and norm:
                hits.append({
                    "question": question,
                    "labels": labels,
                    "normalized": norm,
                    "raw": [raw[label] for label in labels],
                    "kind": "exact",
                })
        options, raw = {}, {}

    for line in path.read_text(encoding="utf-8").split("\n"):
        stripped = line.strip()
        match = QUESTION.match(stripped)
        if match:
            flush()
            question = int(match.group(1))
            continue
        option = OPTION.match(stripped)
        if option:
            label, body = option.group(1), option.group(2).strip()
            if not body:
                continue
            options[label] = normalize(body)
            raw[label] = body
    flush()
    return hits


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="审计重复选项")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--report-dir", type=Path, default=None)
    arguments = parser.parse_args(argv)
    root = arguments.root
    report_dir = arguments.report_dir or (root / "docs" / "exams" / "reports")
    report_dir.mkdir(parents=True, exist_ok=True)

    records = []
    for path in sorted(root.glob("[0-9][0-9][0-9][0-9]/*_试题.md")):
        hits = audit_file(path)
        for hit in hits:
            records.append({"paper": path.stem, "path": str(path.relative_to(root)), **hit})

    records.sort(key=lambda r: (r["paper"], r["question"] or 0))
    json_path = report_dir / "duplicate-options-audit.json"
    json_path.write_text(json.dumps(records, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    lines = ["# 重复选项审计", "",
             "- 扫描全部 `*_试题.md`，同一题内两个选项规范化后完全相同即计入。",
             "- 命中需回原页逐条确认；个别「以上均不对」类题目属正常，不自动判错。", "",
             f"- 命中：**{len(records)}** 条，涉及 **{len({r['paper'] for r in records})}** 套。", ""]
    current = None
    for record in records:
        if record["paper"] != current:
            current = record["paper"]
            lines.append(f"## {current}")
            lines.append("")
            lines.append(f"来源：`{record['path']}`")
            lines.append("")
        lines.append(f"- 第 {record['question']} 题：({'/'.join(record['labels'])}) 相同 → " +
                     " ｜ ".join(f"`{r}`" for r in record["raw"]))
    (report_dir / "duplicate-options-audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"命中 {len(records)} 条，涉及 {len({r['paper'] for r in records})} 套；已写 {json_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
