#!/bin/bash
# ============================================================
# compile_all.sh —— 全量正式构建的稳定入口（Bash 3.2 兼容）
#
# 固定 `build --formal --all`，其余参数原样透传（`--manifest` / `--issues` / `--json`）。
# 只供维护者重建全部正式 PDF 与回执。仅希望阅读或打印时请使用单卷 smoke。
# 退出码沿用 compile.sh（0 通过 / 5 构建失败，诊断状态已保存）。
# ============================================================
# 同 compile.sh：不 cd，好让调用方传的相对 --manifest/--issues 按调用方 cwd 解析。
set -eu
exec "$(dirname "$0")/compile.sh" build --formal --all "$@"
