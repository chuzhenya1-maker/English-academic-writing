"""Count a UTF-8 English abstract, including labels, excluding a trailing Keywords line."""
import argparse
from pathlib import Path
import re
import sys

KW_RE = re.compile(
    r"(?im)^\s*(?:"
    r"#+\s*[*_]*key\s*words?\b"
    r"|[*_]*key\s*words?[*_]*(?:\s*[:：—–]|\s+-\s+|[ \t]*$)"
    r"|([*_]{2,3})key\s*words?\1[ \t]+\S"
    r")"
)
TOKEN_CHARS = r"A-Za-z0-9\u00B2\u00B3\u00B5\u00B9\u00C0-\u024F\u0370-\u03FF\u2070-\u209F"
WORD_RE = re.compile(rf"[{TOKEN_CHARS}]+(?:[.,](?=\d)\d+|[-'’\u2010-\u2013][{TOKEN_CHARS}]+)*")


def count(text):
    body = KW_RE.split(text, maxsplit=1)[0]
    return len(WORD_RE.findall(body))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", help="Abstract only, or omit for UTF-8 stdin.")
    args = parser.parse_args()
    txt = Path(args.path).read_text(encoding="utf-8-sig") if args.path else sys.stdin.buffer.read().decode("utf-8-sig")
    print(count(txt))
