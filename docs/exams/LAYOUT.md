# 试卷目录说明与索引

本仓库的高考数学试卷按「年份_卷别」独立成目录，**目录根为 `docs/exams/`**，例如
`docs/exams/2020_全国Ⅰ卷_理科/`。这与任务书示例 `docs/exams/<年份>_<卷别>/` 一致。

为保住 2017—2026 各卷已产生的 2800+ 份构建/复核回执（其中含人工逐页视觉审查记录），
仓库根保留了一个兼容符号链接：

```
math-gaokao-latex -> docs/exams
```

因此旧回执里的 `math-gaokao-latex/<卷>/...` 路径仍可解析；**项目实体只在
`docs/exams/` 下**，符号链接仅为历史证据与旧命令的兼容别名，不复制任何内容。

## 单卷目录内容

```
<年份>_<卷别>/
  questions.tex        共享题面（由规范 Markdown 生成，勿手改）
  answers.tex          共享答案与解析（由规范 Markdown 生成，勿手改）
  answers_short.tex    共享简答速查（由答案要点生成，勿手改）
  试题版.tex            仅题面，独立编译
  解析版.tex            题面 + 详细解析，独立编译
  简答版.tex            题面 + 答案速查，独立编译
  印刷版.tex            五号字紧凑版，独立编译
  figures/*.tex        TikZ/pgfplots 矢量图
  provenance.json      逐题来源、题面/答案哈希与三角色复核记录
  receipts/build.json  正式构建回执（XeLaTeX + latexmk）
  receipts/review.json 逐页八类视觉审查回执
```

四个入口只引用共享内容文件，题面、答案与解析不重复维护。规范 Markdown 源在仓库根的
`<年份>/` 下：`_试题.md`、`_答案要点.md`、`_解析正文.md`，`_含解析.md` 由生成器确定性
合成。

规范试题 Markdown 只写考生可见的题目和不泄题的说明。若校勘理由含推导、选项或数值答案，应另记于解析或独立的[校勘旁注](docs/STUDENT_EDITION_EDITORIAL_NOTES.md)，不能随试题版排印。

字形优先由 ctex 当前的中文字库提供，缺失的罗马数字、圈号由[内置 OFL 字体子集](common/fonts/README.md)补足，无需另装 Noto 字体。共有字体发生变化后必须重编并重新复核，旧回执仍是旧 PDF 的历史证据。此方案不承诺不同主机的基本字体、分页或 PDF 字节完全一致。

需 XeLaTeX、ctex、latexmk 和 Poppler 的真实 PDF 回归；以下命令在工具缺失时会报告失败而非跳过：

```bash
GAOKAO_REQUIRE_PDF_TESTS=1 python3 -m unittest discover -s math-gaokao-latex/tests \
  -t math-gaokao-latex -p test_student_pdf_quality.py
```

## 全量索引

- `docs/exams/index.json`：逐卷静态身份（paper_id、目录、题数、结构、图稿）。
- `docs/exams/manifest.csv`：来源级清单，每个上游 PDF 一行，含绑定卷、状态与问题号。
- `report.md`、`README_数学.md`、`docs/exams/reports/baseline.md`：当前总量、批次与门禁统计。
- `docs/exams/missing-issues.md`：缺源、源缺陷、答案冲突与待核事项总账。

## 构建与校验

`build <项目目录> [版本]` 是读者使用的试编入口，产物在该卷的 `build/smoke/`。
下面的 `--formal` 是维护者操作，写正式 `build/`、构建回执与状态；构建通过仍需独立的逐页复核。

```bash
# 新克隆、无 PDF / TeX 环境：核对仓库内证据
./docs/exams/compile.sh check-sources --all

# 单卷四版正式构建（以 2009 重庆卷文科为例）
python3 docs/exams/tools/build_projects.py build \
  --manifest docs/exams/source-manifest.json \
  --issues docs/exams/missing-issues.md \
  --paper gk-2009-chongqing-arts --formal

# 严格对照已留存的正式 PDF、输入和工具链
python3 docs/exams/tools/build_projects.py validate-receipts \
  --manifest docs/exams/source-manifest.json --all --require-final
# 严格对照复核与构建证据（需要同一套正式产物和环境）
python3 docs/exams/tools/review_receipts.py check-all --require-current-build \
  --manifest docs/exams/source-manifest.json --issues docs/exams/missing-issues.md
# 只核仓库内报告快照（不要求本机有 PDF）
python3 docs/exams/tools/report.py check --all \
  --manifest docs/exams/source-manifest.json \
  --issues docs/exams/missing-issues.md
```

严格校验要求留存该次正式 PDF 和与回执相同的工具链；工具链路径或字节变化也会令其失效。
独立重编即使页数、文字、渲染一致，PDF 创建时间、字体或 TeX 包差异也可能改变 PDF SHA-256。
请保留正式构建原件；若有意重新构建，请走新 attempt 和重审流程，不要用新哈希覆盖历史裁决。
想比较**同工具链**的两次试编可为两次均设置相同的 `SOURCE_DATE_EPOCH` 与 `FORCE_SOURCE_DATE=1`，
但这不保证跨 TeX 版本、字体或机器逐字节一致。

未完成或存疑的卷不会伪装为完成：`blocked` 卷在 manifest 中带 `issue_ids` 与
`resume_action`，逐题答案可为 `U/PENDING`；只有四版构建、逐页审查与门禁全部通过的卷
才标为 `complete`。
