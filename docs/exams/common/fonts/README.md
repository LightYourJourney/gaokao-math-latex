# Gaokao Archive Symbols

These small regular and bold fallback faces are modified subsets of **Noto Serif CJK SC 2.003**, © 2017–2024 Adobe (http://www.adobe.com/). Noto is a trademark of Google Inc. The renamed subsets are distributed under the [SIL Open Font License 1.1](OFL.txt), not under the repository's CC BY license. The license and copyright in the source font are also retained in its OpenType name table.

These fonts retain only the supported number forms (U+2160–U+217F), enclosed alphanumerics (U+2460–U+24FF), and spaces (U+0020 and U+00A0). XeLaTeX uses these fonts only as a fallback for missing symbols in the CJK roman family; the normal CJK and math fonts are unchanged.

Source: [Noto Serif CJK, Serif2.003 OTC](https://github.com/notofonts/noto-cjk/tree/Serif2.003/Serif/OTC), SC face (zero-based index 2). Obtain both TTC files, or use the identical files from Debian's fonts-noto-cjk package. The input SHA-256s are hardcoded and checked by the reproduction script. With FontTools 4.61.1 and an existing output directory:

    python3 subset_symbols.py /path/to/OTC --output /path/to/output

TeX consumers do not need Python FontTools or the complete TTC fonts installed.
