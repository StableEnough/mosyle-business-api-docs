#!/usr/bin/env python3
"""Pull captured article HTML out of the admin page's window.__docs into data/raw/.

Prerequisite: the populate step in AGENTS.md has run on a logged-in
mybusiness.mosyle.com admin page, so window.__docs holds {articleId: html}.

Usage:
  python fetch_from_admin.py --page <orca-page-id>
  python fetch_from_admin.py --page <id> --orca <path-to-orca> --out <dir>
"""
import argparse
import json
import os
import subprocess

REPO = os.environ.get("MOSYLE_REPO") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BATCH = 5


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--page", required=True, help="Orca browser page id of the admin page")
    ap.add_argument("--orca", default=os.path.expanduser("~/.orca/cli/bin/orca"), help="orca CLI path")
    ap.add_argument("--out", default=os.path.join(REPO, "data", "raw"), help="output dir for <id>.html files")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    titles = json.load(open(os.path.join(REPO, "data", "titles.json")))
    ids = sorted(titles.keys(), key=int)

    def pull(batch):
        idlist = ",".join(batch)
        expr = ("(()=>{const ids=[%s];const o={};ids.forEach(id=>{o[id]=window.__docs[id]||null});"
                "return JSON.stringify(o)})()" % idlist)
        r = subprocess.run([args.orca, "eval", "--page", args.page, "--expression", expr, "--json"],
                           capture_output=True, text=True, timeout=90)
        d = json.loads(r.stdout)
        res = d.get("result", {}).get("result")
        if res is None:
            raise RuntimeError("eval failed: %s" % json.dumps(d.get("error", d))[:300])
        return json.loads(res)

    missing = []
    for i in range(0, len(ids), BATCH):
        batch = ids[i:i + BATCH]
        data = pull(batch)
        for aid in batch:
            html = data.get(aid)
            if not html:
                missing.append(aid)
                continue
            with open(os.path.join(args.out, "%s.html" % aid), "w") as f:
                f.write(html)
        print("batch %s ok (%d)" % (batch, len(batch)), flush=True)

    print("WROTE", len(os.listdir(args.out)), "files; missing:", missing)
    if missing:
        raise SystemExit(1)


if __name__ == "__main__":
    main()