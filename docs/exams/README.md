# 高考数学 LaTeX 项目

> 项目实体位于 `docs/exams/`；仓库根的 `math-gaokao-latex` 是指向它的兼容符号链接，
> 仅用于解析历史构建/复核回执中的旧路径。布局说明见 `docs/exams/LAYOUT.md`。

## 全量状态

- 来源总数：**775**（普通高考 734，春季高考 41）。
- 来源状态：ready 775
- 试卷总数：**773**；manifest 登记生产状态：blocked 131，complete 642
- 批次总数：**619**；manifest 状态：closed 512，closed_with_blockers 97，provenance_verified 10
- 仓库内证据核验（未验本机 PDF 或工具链）：REVALIDATION_REQUIRED 619
- 回执登记为已编译的版本：3092/3092；构建回执状态：succeeded 773
- review 回执状态：passed 773
- 问题总账：1595 条，未解决问题：394，阻塞完成 291。
- 回执日志警告汇总（包含待复核回执）：Overfull 35，Underfull 140，豁免记录 175。
- 回执完整性：build 缺失 0 / 无效 0；review 缺失 0 / 无效 0。
- 待复核或证据不通过：619 批；phase0-b01、phase0-b02、phase0-b03、phase0-b04、phase0-b05、phase0-b06、phase1-b07、phase1-b08、phase1-b09、phase1-b10、phase1-b11、phase1-b12 等（全量见 report.md）。

## 交付物与校验

来源清单：`manifest.csv` 是 `source-manifest.json` 的来源级清单投影，每个上游 PDF 一行。

```bash
python3 docs/exams/tools/manifest_csv.py --manifest docs/exams/source-manifest.json --output docs/exams/manifest.csv --write
python3 docs/exams/tools/report.py render --all --manifest docs/exams/source-manifest.json --issues docs/exams/missing-issues.md
python3 docs/exams/tools/report.py check --all --manifest docs/exams/source-manifest.json --issues docs/exams/missing-issues.md
```

### 一致性审计（只读）

两具只读审计扫描全部 `*_试题.md`，命中清单写入 `docs/exams/reports/`，用于发现「选项/答案不自洽」的源缺陷或转录错误，再回原页复核：

```bash
python3 docs/exams/tools/audit_duplicate_options.py --root .
python3 docs/exams/tools/audit_choice_answers.py --root .
```

命中不必然是错误（图形选项、老卷同行排版会误报，工具已尽量排除），须逐条对照原页确认。

### 题目级 IR 导出（增量能力）

可从已登记的规范 Markdown 题面与逐题 `provenance.json` 生成确定性 JSON，不重新 OCR 或重录题面：

```bash
python3 docs/exams/tools/export_question_ir.py gk-2017-regular-national-1-science --output /tmp/2017-national-1-science.ir.json
```

导出前会核对 `paper_id`、唯一 canonical 来源绑定、manifest 与逐题 provenance 中登记的来源 PDF SHA-256、题数、逐题 ID、source ID 和题面哈希；它不重新打开/哈希 PDF 原件。任一记录不一致即失败。题面以 `body_markdown` 保留解析题块，当前没有结构化证据的 `options`、`equations`、`tables` 与 `source_bbox` 保持 null；图像 Markdown 引用独立列出。项目答案材料只作为 `answer_evidence`，`official_answer` 固定为 null。该工具目前只覆盖已登记规范 Markdown 的导出，不代表 OCR→IR 自动接入或整卷验收。

OCR 整页结果使用独立候选格式，不能自动分配给题号；例如把已登记 JSONL 第 2 条 MinerU 结果绑定到 manifest 来源：

```bash
python3 docs/exams/tools/ocr_candidate_ir.py docs/exams/benchmarks/ocr-runs.jsonl --line 2 --output /tmp/2008-page05-ocr-candidate.json
```

只有在 source ID、PDF SHA、页码与引擎字段匹配时才导出；结果始终 `recognized_unverified` / `needs-review`，并保留页级原文、区域坐标（如有）及已有耗时/缓存/资源记录。`question_id` 为空；人工按原图切分、核对并确认前，不得导入规范题面。

### 本地 OCR 与转录规范

部署、模型下载、路由、交叉核对、人工校对和阶段提交统一遵循 [OCR_WORKFLOW.md](docs/OCR_WORKFLOW.md)。首选 Xiaomi-OCR-0，复杂文档与公式用 PaddleOCR-VL-1.6 交叉验证，批量 PDF 使用 MinerU。统一入口为 `python3 docs/exams/tools/local_ocr.py --help`；模型与依赖固定记录在 `docs/exams/tools/ocr-local-models.json`，运行资产放在忽略目录 `docs/exams/.work/ocr-local/`。
