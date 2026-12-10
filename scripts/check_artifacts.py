#!/usr/bin/env python3
"""Gate for docs/*.md: flag any conversion artifact that scripts/clean_md.py
would fix. Run after clean_md.py; 0 hits (exit 0) = clean, any hit = exit 1.

Fence-aware: content inside ``` blocks is code, not prose, and is skipped.
Patterns are the inverse of clean_md.py's clean_line() fixes, so legitimate
source content (e.g. "add / remove" table cells, **Label:** colons) passes.
"""
import os
import re
import sys

REPO = os.environ.get("MOSYLE_REPO") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(REPO, "docs")

PATTERNS = [
    ("bold_trailing_punct", re.compile(r"\*\*[^*\s][^*]*?[,.]\*\*")),
    ("space_before_punct", re.compile(r"[ \t]+[,.;:]")),
    ("comma_stuck_bold", re.compile(r",\*\*")),
    ("word_stuck_bold", re.compile(r"\w\*\*\w")),
    ("stray_slash_bold", re.compile(r"/\*\*\w+\*\*")),
    ("emphasis_space", re.compile(r"_\s+(Required|Optional)")),
    ("emphasis_star", re.compile(r"(Required|Optional)\*")),
    ("emphasis_slash", re.compile(r"(Required|Optional)\s*/")),
    ("emphasis_multi_us", re.compile(r"(Required|Optional)_{2,}|_{2,}(Required|Optional)")),
    ("empty_emphasis_line", re.compile(r"^[ \t]*[\*_]{2,}[ \t]*$")),
    ("note_asterisk", re.compile(r"^\*Note:")),
    ("double_bullet", re.compile(r"^\*[ \t]+\*[ \t]+")),
    ("single_bullet", re.compile(r"^\*[ \t]+\w")),
    ("lone_backtick", re.compile(r"^[ \t]*`[ \t]*$")),
    ("source_typo", re.compile(r"UDIDis")),
]


def scan(text):
    hits = []
    in_fence = False
    for n, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for name, rx in PATTERNS:
            if rx.search(line):
                hits.append((n, name, line.strip()[:110]))
    return hits


def main():
    total = 0
    for fn in sorted(os.listdir(DOCS)):
        if not fn.endswith(".md"):
            continue
        hits = scan(open(os.path.join(DOCS, fn)).read())
        if hits:
            total += len(hits)
            print("== %s (%d)" % (fn, len(hits)))
            for n, name, s in hits[:40]:
                print("  L%d %-22s %s" % (n, name, s))
    print("TOTAL artifact hits:", total)
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()