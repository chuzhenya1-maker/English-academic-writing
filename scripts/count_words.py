"""Count an English abstract with headings, excluding a final Keywords section."""
import argparse
from pathlib import Path
import re
import sys
from unicodedata import normalize

# A plain word at the start of a wrapped line is not a section label.
# Keep whitespace horizontal so a line break cannot complete a label.
_LABEL = r"key[ \t]*words?"
KW_RE = re.compile(
    rf"^[ \t]*(?:\#{{1,6}}[ \t]+)?(?:"
    rf"[*_]{{0,3}}{_LABEL}[*_]{{0,3}}[ \t]*(?:[:：]|\r?$)"
    rf"|[*_]{{0,3}}{_LABEL}[*_]{{0,3}}(?:[ \t]+-[ \t]+|[ \t]*[—–][ \t]+)"
    # Tightly set headings such as 'Keywords—time, data' need an explicit cue.
    rf"|(?-i:K)ey[ \t]*words?[ \t]*—(?=\S)(?![^\r\n]*—)"
    rf"|(?:\*\*{_LABEL}\*\*|__{_LABEL}__|\*\*\*{_LABEL}\*\*\*|___{_LABEL}___)[ \t]+\S"
    rf")",
    re.IGNORECASE | re.MULTILINE,
)

# Restrict the extra Unicode blocks to letters and digits. In particular,
# Latin-1 includes multiplication and division signs, and superscripts include +.
_EXTRA = "".join(
    chr(cp) for lo, hi in ((0x00B2, 0x024F), (0x0370, 0x03FF),
                           (0x1E00, 0x1FFF), (0x2070, 0x209F))
    for cp in range(lo, hi + 1) if chr(cp).isalpha() or chr(cp).isdigit()
)
_TOKEN = rf"[A-Za-z0-9{_EXTRA}]"
WORD_RE = re.compile(
    rf"{_TOKEN}+(?:(?<=\d)[.,](?=\d){_TOKEN}+|['’\u2010-\u2013-]{_TOKEN}+)*"
)


def count(text):
    text = normalize("NFC", text.lstrip("\ufeff"))
    section = KW_RE.search(text)
    body = text[:section.start()] if section else text
    return len(WORD_RE.findall(body))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", help="Abstract only, or omit for UTF-8 stdin.")
    args = parser.parse_args()
    txt = Path(args.path).read_text(encoding="utf-8-sig") if args.path else sys.stdin.buffer.read().decode("utf-8-sig")
    print(count(txt))
