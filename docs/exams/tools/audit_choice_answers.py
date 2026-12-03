#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""audit_choice_answers.py —— 只读审计「记录的选择题答案字母与选项集合不符」。

与 audit_duplicate_options（同题两选项同文）互补：这一支抓另一类一致性缺陷——
答案要点给出的选择题字母（如 B）在题面里根本没有对应选项（只有 A/C/D），或同题
两选项同文导致答案字母指向不唯一。命中即说明「答案与题面不自洽」，须回原页复核。

不写任何生成物，只读各卷 `_试题.md` 与 `_答案要点.md`，输出
`reports/choice-answer-audit.{md,json}`。判定纯机械：
- 选择题范围 = `_试题.md` 中以「选择/单选/多选」开头的 `##` 分节内出现的题号；
- 答案字母 = 速查表（`| 题号 | …` 或只有 `| 答案 | …`）或逐题 `**答案：X**`；
- 若该字母不在该题实际选项标签内 → `answer-letter-missing`；
- 若该题选项存在完全相同的两项 → `duplicate-makes-answer-ambiguous`。

为避免误报，只在该题解析出至少 4 个「文字选项」时才下判定；图形选项
（`见图 (A)`、整题只有一张四图稿）与解析不全的题一律跳过。

选项形态需覆盖四代排版：
1. 逐行 `（A）正文`（2010s 主流）；
2. 同一行 `（A）…；（B）…`（1990s）；
3. Markdown 列表 `- （A）正文`（2017 北京等）；
4. 五选一 `（E）`（1986 广东）。
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

# 题号行：**12．**、**12．** 题干、**12．（本题满分 $4$ 分）** 前言式。
QUESTION = re.compile(r"^\*\*(\d+)．(?:\*\*|\s|\(|（)")
# 选项标签允许 A—E：1986 广东文/理原卷为五选一。
LABELS = "ABCDE"
# 行首可有 Markdown 列表符「- 」/「* 」，也可能直接是「（A）」；
# 2004 前后天津/广东等卷用无括号「A．正文」；2017 天津、2003 北京用半角「(A)」。
OPTION = re.compile(r"^(?:[-*]\s+)?(?:\\noindent\s*)?(?:(?:（([A-E])）)|(?:\(([A-E])\))|(?:([A-E])[．.]\s*))\s*(.*)$")
# 行内选项：老卷常把（A）…；（B）… 写在同一行；2004/2020 有「A．…　　B．…」。
INLINE_MARK = re.compile(r"(?:\\noindent\s*)?(?:（([A-E])）|\(([A-E])\)|(?:^|[\s　。；;、])([A-E])[．.])")
SECTION = re.compile(r"^##\s+(.+)$")
# 答案速查表：| 题号 | 1 | 2 | ... |
TABLE_HDR = re.compile(r"^\|\s*题号\s*\|")
# 无题号表头：| 答案 | C | A | B | ... |（题号按 1..n 递增）
TABLE_ANSWER_ONLY = re.compile(r"^\|\s*(?:卷内)?答案\s*\|")
# 逐题答案：**答案：D（D）** / **答案：C，$5/3$** / **答案**：D
INLINE_ANSWER = re.compile(r"^\*\*答案\*{0,2}\s*[：:]\s*[（(]?\s*([A-E]+)")
# 老卷（1985—1990 上海/广东）答案按块内子编号写：**（1）答案：D**
SUB_ANSWER = re.compile(r"^\*\*（(\d+)）\s*答案\*{0,2}\s*[：:]\s*[（(]?\s*([A-E]+)")
FRAC = re.compile(r"\\d?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}")
SPACES = re.compile(r"\s+")


def normalize(text: str) -> str:
    text = FRAC.sub(r"(\1)/(\2)", text)
    text = text.replace("（", "(").replace("）", ")")
    text = text.replace("\\left", "").replace("\\right", "")
    return SPACES.sub("", text)


def is_figure_line(line: str) -> bool:
    """图形选项说明行：`见图 (A)`、`四个选项为下列四个图象`、图片引用。"""
    return ("见图" in line or "四个选项" in line or "![" in line
            or line.startswith("[第") or "TikZ 图稿" in line)


def split_inline_options(line: str) -> dict[str, str]:
    """把「（A）x；（B）y；（C）z；（D）w」切成 {A:x, B:y, ...}。

    仅当该行至少出现两个选项标记时才切分（避免误切题干里偶然出现的括号）。
    """
    if is_figure_line(line):
        return {}
    marks = list(INLINE_MARK.finditer(line))
    if len(marks) < 2:
        return {}
    out: dict[str, str] = {}
    for i, m in enumerate(marks):
        label = m.group(1) or m.group(2) or m.group(3)
        start = m.end()
        end = marks[i + 1].start() if i + 1 < len(marks) else len(line)
        body = line[start:end].strip().rstrip("；;，,").strip()
        if body:
            out[label] = normalize(body)
    return out if len(out) >= 2 else {}


def parse_choice_questions(path: Path) -> dict[int, dict[str, str]]:
    """返回 {题号: {A: norm, ...}}，仅选择题范围内。

    选择题范围：
    - 若有「选择题/单选题/多选题」`##` 分节，只取这些分节；
    - 若整卷没有这类分节（1983—1991 常见），退化为整卷所有 `**N．**` 块，
      由「至少 4 个文字选项」这一条兜底，不会把填空题/解答题算进来；
    - 1988—1990 广东卷在 `**1．**` 块内用 `（1）…（25）` 子编号，此时以子编号
      为题号（≥2 个子编号才视为该形态）。
    """
    lines = path.read_text(encoding="utf-8").split("\n")
    CHOICE_KEYS = ("选择题", "单选题", "多选题")
    EXCLUDE_KEYS = ("填空题", "解答题", "计算题", "证明题", "附加题")
    section_titles = [m.group(1) for m in (SECTION.match(l.strip()) for l in lines) if m]
    # 完全没有 `##` 分节（1983—1991 常见）时退化为整卷扫描；否则按分节类型取舍。
    has_sections = bool(section_titles)

    def section_in_scope(title: str) -> bool:
        """选择题分节总是收；明确是填空/解答/附加题的分节排除；其余（「第Ⅰ卷」
        「选做题」等非标准命名）仍收，由「至少 4 个文字选项」兜底。"""
        if any(k in title for k in CHOICE_KEYS):
            return True
        if any(k in title for k in EXCLUDE_KEYS):
            return False
        return True

    # 切成块：(题号 or None, [行])。skip=True 表示当前处于被排除的分节内。
    blocks: list[tuple[int | None, list[str]]] = [(None, [])]
    skip = False
    for line in lines:
        stripped = line.strip()
        sec = SECTION.match(stripped)
        if sec:
            if not has_sections:
                skip = False
                blocks.append((None, []))
            elif section_in_scope(sec.group(1)):
                skip = False
                blocks.append((None, []))
            else:
                skip = True
                blocks.append((None, []))
            continue
        if skip:
            continue
        q = QUESTION.match(stripped)
        if q:
            blocks.append((int(q.group(1)), []))
            # 题号与题干/选项同行（`**13．** …（ ）。A. …`）：把行内剩余部分并入本题块。
            rest = stripped[q.end():].strip()
            if rest.startswith("**"):
                rest = rest[2:].strip()
            if rest:
                blocks[-1][1].append(rest)
            continue
        blocks[-1][1].append(stripped)

    sub_mark = re.compile(r"^（(\d+)）")
    out: dict[int, dict[str, str]] = {}
    for number, body_lines in blocks:
        if number is None:
            continue
        subs = [(i, int(sub_mark.match(l).group(1))) for i, l in enumerate(body_lines)
                if sub_mark.match(l)]
        if len(subs) >= 2:
            # 子编号形态：按子编号切块，各自收集选项
            for k, (pos, sub_no) in enumerate(subs):
                end = subs[k + 1][0] if k + 1 < len(subs) else len(body_lines)
                opts = _collect_options(body_lines[pos:end])
                if opts:
                    out[sub_no] = opts
            continue
        opts = _collect_options(body_lines)
        if opts:
            out[number] = opts
    return out


def _collect_options(body_lines: list[str]) -> dict[str, str]:
    current: dict[str, str] = {}
    for stripped in body_lines:
        if not stripped:
            continue
        if is_figure_line(stripped):
            continue
        inline = split_inline_options(stripped)
        if inline:
            current.update(inline)
            continue
        # 题干与选项同段：「…（ ）。A. $x^2$；B. …」——先按行内切分，再试整行。
        if re.search(r"[（(]\s*[）)]", stripped):
            tail = re.split(r"[）)]", stripped, maxsplit=1)
            if len(tail) == 2:
                embedded = split_inline_options(tail[1])
                if len(embedded) >= 3:
                    current.update(embedded)
                    continue
        opt = OPTION.match(stripped)
        if opt:
            label = opt.group(1) or opt.group(2) or opt.group(3)
            body = (opt.group(4) or "").strip()
            if body:
                current[label] = normalize(body)
    return current


def parse_answers(path: Path) -> dict[int, str]:
    """合并三种答案来源，返回 {题号: 字母}。

    优先速查表（可能有多张，如上海卷的 1–11 与 12–22 两张）；再用逐题
    `**答案：X**` 补未覆盖题。无题号表 `| 答案 | … |` 只在卷内没有带题号
    表时才采用，避免把选择题段（如 12–16）错位当成 1–5 题。
    """
    lines = path.read_text(encoding="utf-8").split("\n")
    table: dict[int, str] = {}
    saw_numbered = False

    # 1) 所有带题号表头：| 题号 | 12 | 13 | ... |
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if not TABLE_HDR.match(stripped):
            continue
        saw_numbered = True
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        numbers = cells[1:]
        for follow in lines[idx + 1: idx + 3]:
            if re.match(r"^\|\s*(?:卷内)?答案\s*\|", follow.strip()):
                vals = [c.strip() for c in follow.strip().strip("|").split("|")][1:]
                for n, v in zip(numbers, vals):
                    if re.fullmatch(r"\d+", n) and re.fullmatch(r"[A-E]", v):
                        table[int(n)] = v
                break

    # 2) 只有 | 答案 | C | A | ... | 的单行（题号 1..n）。卷内已有带题号表时，
    #    这一行通常只是其中一段的快捷写法，跳过以免错位。
    if not saw_numbered:
        for line in lines:
            stripped = line.strip()
            if TABLE_ANSWER_ONLY.match(stripped):
                vals = [c.strip() for c in stripped.strip("|").split("|")][1:]
                letters = [v for v in vals if re.fullmatch(r"[A-E]", v)]
                if len(letters) >= 5:
                    for i, v in enumerate(letters, start=1):
                        table[i] = v
                break

    # 3) 逐题答案：三种写法
    #    a. `**答案：X**` / `> **答案：CD**` / `> **答案：（C）…**`（按最近的 **N．** 归属）；
    #    b. 老卷 `**（3）答案：D**` 子编号（1985—1990 上海/广东，整卷顺序编号）；
    #    c. 逐题答案缺失时按位置顺序补号（仅当题面题数与该卷答案块数一致时启用）。
    seen_multiple: dict[int, tuple[str, ...]] = {}
    question: int | None = None
    sub_queue: list[str] = []
    for line in lines:
        stripped = line.strip().lstrip(">").strip()
        q = QUESTION.match(stripped)
        if q:
            question = int(q.group(1))
            # `**1．** **答案：C。**`：答案与题号同行，不能丢。
            rest = stripped[q.end():].strip().lstrip("*").strip()
            if rest.startswith("答案"):
                m_same = re.match(r"^答案\s*[：:]\s*[（(]?\s*([A-E]+)", rest)
                if m_same and question not in table and question not in seen_multiple:
                    letters = m_same.group(1)
                    if len(letters) == 1:
                        table[question] = letters
                    else:
                        seen_multiple[question] = tuple(letters)
            continue
        sub = SUB_ANSWER.match(stripped)
        if sub:
            sub_queue.append(sub.group(2))
            continue
        m = INLINE_ANSWER.match(stripped)
        if not m:
            continue
        if question is None:
            continue
        letters = m.group(1)
        if question not in table and question not in seen_multiple:
            if len(letters) == 1:
                table[question] = letters
            else:
                seen_multiple[question] = tuple(letters)
    # 子编号序列：按出现顺序编号 1..n
    if sub_queue and not table:
        for i, letters in enumerate(sub_queue, start=1):
            if len(letters) == 1:
                table[i] = letters
            else:
                seen_multiple[i] = tuple(letters)
    return table, seen_multiple


def is_figure_option(body: str) -> bool:
    """选项正文是图形引用（见图 (A)、图A、![…] 等），文字层不可比较。"""
    b = body.strip()
    if not b:
        return True
    if is_figure_line(b):
        return True
    if re.fullmatch(r"图\s*[A-E]?", b):
        return True
    return False


def audit(root: Path) -> list[dict]:
    hits: list[dict] = []
    for qpath in sorted(root.glob("[0-9][0-9][0-9][0-9]/*_试题.md")):
        apath = qpath.with_name(qpath.name.replace("_试题.md", "_答案要点.md"))
        if not apath.is_file():
            continue
        choices = parse_choice_questions(qpath)
        answers, multi = parse_answers(apath)
        for number, opts in choices.items():
            text_opts = {k: v for k, v in opts.items() if not is_figure_option(v)}
            # 至少 4 个文字选项才判定；不足说明是图形选项或解析不全，跳过以免误报。
            if len(text_opts) < 4:
                continue
            letters = multi.get(number)
            if letters is None:
                single = answers.get(number)
                if single is None:
                    continue  # 速查表/逐题均未覆盖（选做、U/PENDING 等）不判
                letters = (single,)
            missing = [x for x in letters if x not in text_opts]
            if missing:
                hits.append({
                    "paper": qpath.stem, "question": number, "kind": "answer-letter-missing",
                    "answer": "".join(letters), "options": sorted(text_opts),
                })
                continue
            seen: dict[str, list[str]] = {}
            for label, norm in text_opts.items():
                seen.setdefault(norm, []).append(label)
            dup = [ls for ls in seen.values() if len(ls) > 1]
            if dup:
                hits.append({
                    "paper": qpath.stem, "question": number,
                    "kind": "duplicate-makes-answer-ambiguous",
                    "answer": "".join(letters), "duplicate": dup,
                })
    hits.sort(key=lambda h: (h["paper"], h["question"], h["kind"]))
    return hits


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="审计选择题答案与选项自洽性")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--report-dir", type=Path, default=None)
    arguments = parser.parse_args(argv)
    root = arguments.root
    report_dir = arguments.report_dir or (root / "docs" / "exams" / "reports")
    report_dir.mkdir(parents=True, exist_ok=True)

    hits = audit(root)
    (report_dir / "choice-answer-audit.json").write_text(
        json.dumps(hits, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    lines = ["# 选择题答案/选项自洽审计", "",
             "机械检查：答案要点给出的选择题字母是否落在该题实际选项内，以及选项是否重复到使答案不唯一。",
             "", f"- 命中：**{len(hits)}** 条，涉及 **{len({h['paper'] for h in hits})}** 套。", ""]
    current = None
    for h in hits:
        if h["paper"] != current:
            current = h["paper"]
            lines.append(f"## {current}")
            lines.append("")
        if h["kind"] == "answer-letter-missing":
            lines.append(f"- 第 {h['question']} 题：答案记 **{h['answer']}**，但选项仅 {h['options']} → 答案字母无对应项")
        else:
            lines.append(f"- 第 {h['question']} 题：选项 {h['duplicate']} 内容相同，答案 **{h['answer']}** 指向不唯一")
    (report_dir / "choice-answer-audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"命中 {len(hits)} 条，涉及 {len({h['paper'] for h in hits})} 套；已写 {report_dir}/choice-answer-audit.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
