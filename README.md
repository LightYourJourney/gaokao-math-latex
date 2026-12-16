# 高考数学真题 LaTeX 题库

1952–2026 年高考数学真题的转录与排版工程：每卷有规范 Markdown 源（题面、答案要点、解析正文），由工具生成 LaTeX，再编译出试题版、解析版、简答版、印刷版四个版本；题图以 TikZ/PGFPlots 重绘为主；少量需保留原始视觉信息的素材（如 2018 上海春季 Q19 的情境照片）例外。

当前规模与状态见 [README_数学.md](README_数学.md)（由工具生成，勿手改），完整构建与复核报告见 [report.md](report.md)。

## 目录

| 路径 | 内容 |
|---|---|
| `<年份>/` | 各卷的规范 Markdown 源与题图草稿 |
| [`docs/exams/`](docs/exams/) | LaTeX 工程：每卷一个目录，另有 `tools/`、`tests/`、`reports/` 与 [来源总账](docs/exams/manifest.csv)。根目录的 `math-gaokao-latex` 是兼容符号链接 |
| `math-gaokao-2017-2026/` | 早期的 2017–2026 全国卷工程与 Markdown → LaTeX 转换器 |
| `docs/` | 实施计划与流程审计 |

## 使用

用 Git 克隆仓库以保留符号链接（Windows 建议 WSL）。命令都在仓库根目录运行。

**生成一卷 PDF。** 需要 Python 3.12（已测试）、Git、含中文支持的 TeX Live、latexmk 和 Poppler。
macOS 可安装完整 MacTeX 与 Poppler；Debian/Ubuntu 可安装
`texlive-xetex texlive-lang-chinese texlive-latex-extra texlive-pictures latexmk poppler-utils`。

```bash
# 演示：省略版本名会生成四版；也可追加 试题版、解析版、简答版 或 印刷版
./docs/exams/compile.sh build '2009_重庆卷_文科'
```

输出在 `docs/exams/2009_重庆卷_文科/build/smoke/`。只写试编产物，不改正式 PDF、回执或状态。
PDF 不随源码分发。找卷请先查 [试卷目录索引](docs/exams/index.json)。

**检查新克隆。** 以下命令只核仓库内的来源、生成物和回执绑定，不需要 TeX、PDF 或 OCR 权重。
`REVALIDATION_REQUIRED` 表示仍有历史回执或批次待重新验证，不等于本机编译通过；加 `--require-final` 可拒绝这种状态。

```bash
./docs/exams/compile.sh check-sources --all
# 全套本地测试需完整 Git 历史和 TeX/Poppler，部分测试还读取历史 Git 对象
python3 -m unittest discover -s docs/exams/tests -t docs/exams
```

维护者要比对历史构建的精确 PDF 字节和工具链，请看 [严格验证与复建](docs/exams/LAYOUT.md#构建与校验)。

年份 Markdown 里的 `images/*.png` 题图链接与指向 `_raw/`、`原卷PDF/` 的原卷链接都是逻辑引用：位图与原卷 PDF 不入库，在本仓库里会显示为断图。题图以 `docs/exams/<卷>/figures/` 下的 TikZ 源为准；原卷可按 [来源清单](docs/exams/manifest.csv) 的生效提交号及 SHA-256 从 deekur/gaokaomath 取得；当个别来源采用勘误版本时，清单同时登记全局库存版本与该条生效版本。详见[来源与复核](docs/exams/docs/PROVENANCE.md)。

## 来源与许可

- 真题原件来自 [deekur/gaokaomath](https://github.com/deekur/gaokaomath)（CC BY 4.0）。试题版权归命题方或出版方所有。
- 本仓库的转录、解析、LaTeX 源、TikZ 图与工具采用 [CC BY 4.0](LICENSE) 许可：转载或改编须署名并注明修改。
