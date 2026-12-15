"""Reproduce the OFL symbol fonts from the pinned Noto Serif CJK SC faces (FontTools 4.61.1)."""

import argparse
import hashlib
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

SOURCE_SHA256 = {
    "Regular": "5d9c31a059600193c9d7968a998bde886ccdc77e934006ad243b41794c496a7d",
    "Bold": "1505ee3b9c0890fae6302ee0e9c6fd74d690f4a55a6ace1d9944f3f6352d622d",
}
SYMBOLS = (0x20, 0xA0, *range(0x2160, 0x2180), *range(0x2460, 0x2500))
FAMILY = "Gaokao Archive Symbols"


def subset_weight(source: Path, destination: Path, weight: str) -> None:
    expected = SOURCE_SHA256[weight]
    if hashlib.sha256(source.read_bytes()).hexdigest() != expected:
        raise ValueError(f"SHA-256 mismatch: {source}")
    # The pinned OTC has the Simplified Chinese face at zero-based index 2.
    with TTFont(source, fontNumber=2, recalcTimestamp=False) as font:
        if font["name"].getDebugName(1) != "Noto Serif CJK SC":
            raise ValueError(f"unexpected font family: {source}")
        options = subset.Options()
        options.name_IDs = ["*"]
        options.name_languages = ["*"]
        options.name_legacy = True
        options.layout_features = []
        subsetter = subset.Subsetter(options=options)
        subsetter.populate(unicodes=SYMBOLS)
        subsetter.subset(font)

        postscript = f"GaokaoArchiveSymbols-{weight}"
        face = FAMILY if weight == "Regular" else f"{FAMILY} {weight}"
        renamed = {
            1: FAMILY, 3: f"2.003;GaokaoArchiveSymbols;{weight}", 4: face,
            6: postscript, 16: FAMILY, 18: face,
        }
        for record in font["name"].names:
            if record.nameID in renamed:
                record.string = renamed[record.nameID].encode(record.getEncoding())
        cff = font["CFF "].cff
        cff.fontNames = [postscript]
        top = cff.topDictIndex[0]
        top.FullName, top.FamilyName = face, FAMILY
        if hasattr(top, "FontName"):
            top.FontName = postscript
        for index, descriptor in enumerate(getattr(top, "FDArray", ())):
            if hasattr(descriptor, "FontName"):
                descriptor.FontName = f"{postscript}-{index}"
        font.save(destination / f"{postscript}.otf")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("otc_directory", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    for weight in SOURCE_SHA256:
        source = args.otc_directory / f"NotoSerifCJK-{weight}.ttc"
        subset_weight(source, args.output, weight)


if __name__ == "__main__":
    main()
