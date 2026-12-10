#!/usr/bin/env python3
"""Convert captured Mosyle API article HTML -> Markdown and build the repo docs."""
import sys, re, os, json
import html2text
from bs4 import BeautifulSoup

REPO = os.environ.get("MOSYLE_REPO") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TITLES = json.load(open(os.path.join(REPO, "data", "titles.json")))
RAW = os.path.join(REPO, "data", "raw")

# (article_id, slug) in logical/doc order
ORDER = [
    ("4",  "first-steps"),
    ("18", "devices-list"),
    ("6",  "devices-update"),
    ("7",  "devices-shutdown"),
    ("8",  "devices-restart"),
    ("37", "devices-wipe"),
    ("27", "devices-assign"),
    ("38", "devices-unassign"),
    ("40", "devices-lock"),
    ("34", "devices-lost-mode-ios"),
    ("51", "devices-activation-lock"),
    ("32", "devices-custom-variables"),
    ("43", "devices-custom-attrs-list"),
    ("44", "devices-custom-attrs-create"),
    ("45", "devices-custom-attrs-assign"),
    ("46", "devices-custom-attrs-update"),
    ("48", "devices-custom-attrs-remove"),
    ("50", "devices-custom-attrs-delete"),
    ("19", "users-list"),
    ("21", "users-create"),
    ("20", "users-update"),
    ("22", "user-groups-list"),
    ("23", "user-groups-create"),
    ("24", "user-groups-update"),
    ("25", "user-groups-add-users"),
    ("26", "user-groups-remove-users"),
    ("33", "device-groups-list"),
    ("35", "device-groups-get-info"),
    ("36", "device-groups-add-remove-device"),
    ("39", "action-logs-list"),
    ("52", "cisco-ise-add-remove"),
    ("53", "cisco-ise-list"),
    ("47", "mosyle-logs-stream"),
]

CATEGORIES = [
    ("Getting Started", ["4"]),
    ("Devices", ["18", "6", "7", "8", "37", "27", "38", "40", "34", "51",
                 "32", "43", "44", "45", "46", "48", "50"]),
    ("Users", ["19", "21", "20"]),
    ("User Groups", ["22", "23", "24", "25", "26"]),
    ("Device Groups", ["33", "35", "36"]),
    ("Action Logs", ["39"]),
    ("Cisco ISE", ["52", "53"]),
    ("Mosyle Logs Stream", ["47"]),
]


def detect_lang(code):
    c = code.lstrip()
    if c.startswith("curl"):
        return "bash"
    if c.startswith("HTTP/"):
        return "http"
    if c.startswith("{") or c.startswith("["):
        return "json"
    return "text"


def make_h2t():
    h = html2text.HTML2Text()
    h.body_width = 0
    h.ignore_images = False
    h.ignore_links = False
    h.mark_code = False
    h.escape_snob = False
    h.ul_item_mark = "-"
    return h


def cell_md(c):
    h = html2text.HTML2Text()
    h.body_width = 0
    h.ignore_links = False
    t = h.handle(str(c))
    t = t.strip()
    t = re.sub(r"(?: {2,}\n|\n\s*\n)\s*", "<br>", t)  # <br>/<p> -> GFM line break
    t = re.sub(r"(<br>)+", "<br>", t)
    t = re.sub(r"\s+", " ", t)  # remaining single newlines are soft wraps
    t = re.sub(r"\s+([*_])", r"\1", t)  # fix "_Required _" -> "_Required_"
    return t.strip().replace("|", "\\|")


def table_to_md(tbl):
    matrix = [[cell_md(c) for c in tr.find_all(["td", "th"])]
              for tr in tbl.find_all("tr")]
    matrix = [r for r in matrix if r]
    if not matrix:
        return ""
    n = max(len(r) for r in matrix)
    for r in matrix:
        r += [""] * (n - len(r))
    out = ["| " + " | ".join(matrix[0]) + " |",
           "|" + "|".join(["---"] * n) + "|"]
    out += ["| " + " | ".join(r) + " |" for r in matrix[1:]]
    return "\n".join(out)


def _placeholder(el, token):
    el.name = "p"
    for a in list(el.attrs):
        del el[a]
    el.clear()
    el.append(token)


def convert(html):
    soup = BeautifulSoup(html, "html.parser")
    for t in soup(["script", "style"]):
        t.decompose()
    blocks = []  # (token, replacement)
    for i, tbl in enumerate(soup.find_all("table")):
        token = "QQTBL%dQQ" % i
        blocks.append((token, table_to_md(tbl)))
        _placeholder(tbl, token)
    for i, cv in enumerate(soup.select(".codeview")):
        ta = cv.find("textarea")
        code = (ta.get_text() if ta else cv.get_text()).rstrip("\n").expandtabs(4)
        token = "QQCB%dQQ" % i
        blocks.append((token, "```%s\n%s\n```" % (detect_lang(code), code)))
        _placeholder(cv, token)
    md = make_h2t().handle(str(soup))
    for token, repl in blocks:
        md = md.replace(token, "\n\n" + repl + "\n\n")
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"(?m)^[ \t]*[\*_]{2,}[ \t]*$", "", md)
    md = re.sub(r"\*\*[ \t]+\*\*", "", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"


def build():
    docs_dir = os.path.join(REPO, "docs")
    os.makedirs(docs_dir, exist_ok=True)
    slug_by_id = {aid: slug for aid, slug in ORDER}
    new = [a for a in TITLES if a not in slug_by_id]
    gone = [a for a in slug_by_id if a not in TITLES]
    if new or gone:
        sys.exit("ORDER/CATEGORIES out of sync with data/titles.json. Add to to_md.py: %s. "
                 "Remove from to_md.py: %s" % ([(a, TITLES[a]) for a in new], gone))
    captured = open(os.path.join(REPO, "data", "captured.txt")).read().strip()
    written = []
    for idx, (aid, slug) in enumerate(ORDER, 1):
        html = open(os.path.join(RAW, "%s.html" % aid)).read()
        md = convert(html)
        title = TITLES[aid]
        body = "# %s\n\n%s" % (title, md)
        fn = "%02d-%s.md" % (idx, slug)
        with open(os.path.join(docs_dir, fn), "w") as f:
            f.write(body)
        written.append((fn, aid, title))
    # README
    lines = ["# Mosyle Business API Documentation", "",
             "> **Unofficial mirror.** Not affiliated with or endorsed by Mosyle. "
             "The content is © Mosyle; this repo is a Markdown copy for easier reading and search. "
             "The official docs are in the Mosyle Business admin UI.", "",
             "**Version %s** (date-based; captured %s)" % (captured.replace("-", "."), captured), "",
             "Extracted from the Mosyle Business admin UI "
             "(Organization → Integrations → Mosyle API Integration → "
             "“check our documentation”).", "",
             "- Source endpoint: `https://businessapi.mosyle.com/v1` "
             "(logs stream: `https://businessapilogs.mosyle.com/v1`)",
             "- Auth: JWT bearer token; obtain via `POST /v1/login` "
             "(see [First Steps](docs/01-first-steps.md)).",
             "- Postman/Insomnia sample: "
             "`https://mybusiness.mosyle.com/downloads/api-docs/API%20Business.json` "
             "(requires an admin login).",
             "- %d articles." % len(written),
             "- License: the docs are © Mosyle. The scripts in `scripts/` are MIT (see `scripts/LICENSE`).",
             "- Changes between captures: see [CHANGELOG](https://github.com/StableEnough/mosyle-business-api-docs/blob/main/CHANGELOG.md).", "",
             "## Contents", ""]
    for cat, ids in CATEGORIES:
        lines.append("### %s" % cat)
        lines.append("")
        for aid in ids:
            slug = slug_by_id[aid]
            # find filename
            fn = next(f for f, a, t in written if a == aid)
            num = fn.split("-")[0]
            lines.append("- [%s](docs/%s) _(article %s)_" % (TITLES[aid], fn, aid))
        lines.append("")
    readme = "\n".join(lines)
    with open(os.path.join(REPO, "README.md"), "w") as f:
        f.write(readme)
    # MkDocs site: docs/index.md is the README with links relative to docs/
    with open(os.path.join(docs_dir, "index.md"), "w") as f:
        f.write(readme.replace("(docs/", "("))
    nav = [{"Home": "index.md"}]
    for cat, ids in CATEGORIES:
        entries = []
        for aid in ids:
            fn = next(f for f, a, t in written if a == aid)
            entries.append({TITLES[aid].split(" - ", 1)[-1]: fn})
        nav.append({cat: entries})
    with open(os.path.join(REPO, "data", "nav.yml"), "w") as f:
        json.dump({"nav": nav}, f, indent=1)  # JSON is valid YAML
    print("WROTE %d docs + README.md to %s" % (len(written), REPO))
    for fn, aid, title in written:
        print("  %s  (id %s)  %s" % (fn, aid, title))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--build":
        build()
    elif len(sys.argv) > 1:
        for f in sys.argv[1:]:
            print("=" * 30, f)
            print(convert(open(f).read()))
    else:
        print("usage: to_md.py --build | <file.html> [...]")