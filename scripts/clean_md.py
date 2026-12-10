#!/usr/bin/env python3
"""Fence-aware cleanup of conversion artifacts in the Mosyle docs markdown."""
import re, glob, os

REPO = os.environ.get("MOSYLE_REPO") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(REPO, "docs")
BT = chr(96)  # backtick

def clean_line(l):
    # bold: move trailing , or . outside the closing ** (labels like
    # **Example Request:** keep their colon; content must not start with space)
    l = re.sub(r"\*\*([^*\s][^*]*?)([,.])\*\*", r"**\1**\2", l)
    # drop space before , . ; :
    l = re.sub(r"[ \t]+([,.;:])", r"\1", l)
    # ensure a space after a comma when a bold span follows
    l = re.sub(r",(\*\*)", r", \1", l)
    # add a space before a bold span stuck to a preceding word (opening ** only)
    l = re.sub(r"(\w)\*\*(?=\w)", r"\1 **", l)
    # stray slash outside bold endpoint:  /**users**  ->  **/users**
    l = re.sub(r"/\*\*(\w+)\*\*", r"**/\1**", l)
    # table emphasis artifacts:  _ Required_ / _Required*_ / _Required /_ / _Required___
    l = re.sub(r"_\s*(Required|Optional)\s*/_*", r"_\1_", l)
    l = re.sub(r"_\s*(Required|Optional)_+", r"_\1_", l)
    l = re.sub(r"_\s*(Required|Optional)\*?_", r"_\1_", l)
    # literal "*Note:" callout -> bold label
    l = re.sub(r"^\*Note:", "**Note:**", l)
    # literal double bullet "* * text" -> "- text"
    l = re.sub(r"^\*[ \t]+\*[ \t]+(?=\w)", "- ", l)
    # literal single bullet "* text" -> "- text"
    l = re.sub(r"^\*[ \t]+(?=\w)", "- ", l)
    # source typo: stuck words
    l = l.replace("UDIDis", "UDID is")
    return l

def clean_file(path):
    lines = open(path).read().split("\n")
    out, inf = [], False
    for l in lines:
        if l.lstrip().startswith(BT * 3):
            inf = not inf
            out.append(l)
            continue
        if inf:
            out.append(l)          # leave code fences untouched
            continue
        if l.strip() == BT:        # stray lone-backtick line (empty <code> junk)
            continue
        out.append(clean_line(l))
    t = "\n".join(out)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.rstrip("\n") + "\n"

def main():
    changed = 0
    for fn in sorted(glob.glob(os.path.join(DOCS, "*.md"))):
        old = open(fn).read()
        new = clean_file(fn)
        if new != old:
            open(fn, "w").write(new)
            changed += 1
            print("cleaned %s" % os.path.basename(fn))
    print("== %d file(s) changed ==" % changed)

if __name__ == "__main__":
    main()