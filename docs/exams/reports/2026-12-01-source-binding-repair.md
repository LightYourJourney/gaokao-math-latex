# 来源绑定修复报告：2012 辽宁卷文科

日期：2026-12-01
批次：`phase8-b80`
试卷：`gk-2012-liaoning-arts`（`2012_辽宁卷_文科`）
manifest revision：12836 → 12837（transaction `6b366f95-804f-43cf-a47e-3b4cc5f3e2db`）

## 1. 发现方式

对全库 770 卷的 canonical 来源做年份与省份交叉核对（manifest `papers.source_ids` ↔ `sources.paper_id`），发现本卷绑定的来源是：

- `src-ee2c99e8…`，`raw_paper_name = 2014江西文.pdf`，`upstream_path = 普通高考/2014/2014江西文.pdf`，artifact SHA-256 `a07a8766…`。

而本卷题面来自：

- `src-e8668f04…`，`raw_paper_name = 2012辽宁文.pdf`，`upstream_path = 普通高考/2012/2012辽宁文.pdf`，artifact SHA-256 `5c089ebb…`，此前 `paper_id = null`（未绑定）。

全库同类检查只发现这一处；另有两卷来源文件名标 `2002大纲2…`，但 PDF 正文与 manifest 年份均为 2007，属上游命名问题，不是错绑。

## 2. 证据

| 证据 | 2012辽宁文.pdf | 2014江西文.pdf |
| --- | --- | --- |
| 卷首标题 | `2012 普通高等学校招生考试 (辽宁卷文)` | `2014 普通高等学校招生考试 (江西卷文)` |
| 第 1 题 | 向量 $\boldsymbol a=(1,-1)$、$\boldsymbol b=(2,x)$，$\boldsymbol a\cdot\boldsymbol b=1$ | 复数 $z(1+\mathrm i)=2\mathrm i$，求 $\vert z\vert$ |
| 第 17 题 | 角 $A,B,C$ 成等差数列 | —（题序不同） |
| SHA-256 | `5c089ebbe0b77bdbdae36fa76fdeceeb2261fb39d3f9cb306bcd481081434581` | `a07a8766b64c5d7db2971e88231b2162a1b8776c66b077763eefa50786b287b2` |

本卷 `questions.tex` 的 Q1、Q3（复数 $1/(1+\mathrm i)$）、Q17 与 2012 辽宁文逐字一致，且不含 2014 江西文 Q1 的 `2i`/`|z|` 记号，确认**题面内容正确，仅来源绑定与 provenance 的 source_id/source_sha256 记错**。

## 3. 处置

- 用一个 `state` 事务完成双向改绑：`sources.paper_id/paper_relation` 与 `papers.source_ids` 同步交换；
- `2012_辽宁卷_文科/provenance.json` 全部 24 题的 `source_ref.source_id` 与 `source_sha256` 同步为 2012 辽宁文；
- 题面、答案、图稿与四版入口文件均未改动；构建/审查回执未重建。

## 4. 验证

```text
source_manifest.py validate                         → 通过
provenance.py check-batch phase8-b80                → OK：1 卷
build_projects.py validate-receipts --require-final
  --require-current-inputs --paper gk-2012-liaoning-arts → OK：1 卷
solution_sources.py check-batch phase8-b80          → 1 套全部通过
export_question_ir.py gk-2012-liaoning-arts         → 24 题，source_pdf_sha256=5c089ebb…
```

题面/答案哈希由 `provenance.validate_provenance(..., recompute=True)` 现场重算，与修复前一致。

## 5. 影响

- 试卷 770、complete 652、blocked 118 不变；
- 未绑定来源 6 卷不变：`2014江西文`（本次回到未绑定）、`2014湖北文`、`2014湖北理`、`2026上海`、`2026全国1`、`2026天津`；
- `blocked-ledger.md` 由 107 卷补齐至 118 卷，新增条目全部取自 manifest 的 `resume_action`，未新增判断。

## 6. 遗留

`2012/2012_数学真题_辽宁文_{试题,答案要点,解析正文,含解析}.md` 的 YAML 头仍保留入库时的错误 `source_id/source_sha256`（`a07a8766…`）。这些字段不参与生成器输出，但属于生成输入树；改正会使 `phase8-b80` 构建回执 stale，需按「改源 → 重生成 → 重构建 → 逐页比对后转签」流程处理。本次不动，登记为后续批次级任务。
