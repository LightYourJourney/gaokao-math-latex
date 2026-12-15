# 来源版本与逐题记录

## 固定清单和逐件勘误

`source-manifest.json` 的 `upstream.commit`、`source_id`、`upstream_path`、`git_blob_oid` 标识固定清单上的原始条目。若确有同路径勘误，`upstream_override` 登记勘误提交、有效 blob、原 PDF 的 SHA-256 和字节数，以及可追读的裁决编号。卷内逐题 `source_sha256`、`artifact` 和材料化均指向**有效**文件，不改稳定 `source_id`。

唯一已登记的例外是 2010 天津文（[ISSUE-1523](../missing-issues.md#issue-1523)）：原始清单文件保留在 [34c13a6](https://github.com/deekur/gaokaomath/commit/34c13a6cf632c0b69c95f89b9b923bbc4a08924d)，本库实际据 [8e715a8](https://github.com/deekur/gaokaomath/commit/8e715a8248b82886271c169c56206cda5fdcebef) 同路径勘误版转录。这不是对其他同提交修改的自动接纳，也不等于官方认定。

从仓库根目录运行下列只读核对。上游克隆需含两条固定提交的 Git 树；可用 `--no-checkout --filter=blob:none` 并按完整 SHA 获取缺少的提交，不必先获取全部 PDF。

```sh
python3 docs/exams/tools/source_manifest.py inventory \
  --repo <上游Git克隆目录> \
  --commit 34c13a6cf632c0b69c95f89b9b923bbc4a08924d \
  --expect-total 775 --expect-root regular=734 --expect-root spring=41 \
  --check docs/exams/source-manifest.json
python3 docs/exams/tools/manifest_csv.py --check
```

清单核对匹配两个提交中的路径与 blob，不读取全部文件字节。`manifest.csv` 同时投影 `inventory_commit/inventory_git_blob_oid` 和 `effective_commit/effective_git_blob_oid`；`source_sha256` 对应后者。若要单件核验，从相应提交取 PDF 再与登记的 SHA-256 比对。材料化优先取有效 Git blob，必要时使用有效提交的 raw/ZIP；若目标路径已有原件，工具拒绝覆盖，宜另用无检出的上游副本。

CC BY 4.0 覆盖本项目可授权的转录、编校与工具成果；上游文件的原试题权利仍依具体材料。引用或改编时保留原来源链接、提交与勘误来路，并说明修改。

## 逐题和导出边界

`export_question_ir.py PAPER_ID` 可导出已登记的档案卷，包括 blocked。它校验预期卷号、内部题序（保留原显示题号）、当前题面/答案摘要及关联问题归属；不重新读取 PDF。IR 另列 `production_state`、卷级 `blocking_issue_ids` 和逐题 `conflict_status/issue_ids`。转录经过字面核对不表示答案结论已定。

`--require-complete` 只按 manifest 的内容状态及当前逐题证据过滤，拒绝 blocked、未解决阻塞、未知答案或未通过转录核对的卷。它不验证本机构建工具链、生成 PDF 或视觉审查，不是发布门禁。所有导出的 `official_answer` 仍为空。

2007 山东卷理科第 9 题保留原文字面，不把推测的负号或旧答案 D 写成既定结论。答案标 `U/PENDING`，见 [ISSUE-1570](../missing-issues.md#issue-1570)；该卷停在 blocked，新答案产物尚待真实重构建及复核，历史回执未刷新。
