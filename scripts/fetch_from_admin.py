#!/usr/bin/env python3
"""Fetch the article list and every article from a logged-in Mosyle admin page.

Writes data/titles.json, data/raw/<id>.html and data/captured.txt (today's date).
Read-only: runs jQuery POSTs inside the admin page via the Orca CLI; never
navigates it. Requires MOSYLE_COMPANY_ID (the usertab_current_idcompany value
the admin UI sends; see the page's network requests). It is deliberately not
stored in the repo.

Usage:
  MOSYLE_COMPANY_ID=<id> python fetch_from_admin.py --page <orca-page-id>
"""
import argparse
import datetime
import json
import os
import re
import subprocess

REPO = os.environ.get("MOSYLE_REPO") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BATCH = 11
BASE = "screens/scules/mdm/api/"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--page", required=True, help="Orca browser page id of a logged-in mybusiness.mosyle.com page")
    ap.add_argument("--orca", default=os.environ.get("ORCA_CLI_COMMAND") or "orca", help="orca CLI path")
    ap.add_argument("--out", default=os.path.join(REPO, "data", "raw"))
    args = ap.parse_args()
    company = os.environ.get("MOSYLE_COMPANY_ID")
    if not company:
        raise SystemExit("set MOSYLE_COMPANY_ID")
    post = json.dumps("usertab_current_os=mac&usertab_current_idcompany=" + company)

    def run_js(body):
        expr = "(async()=>{const post=%s;const fetchPost=(u)=>new Promise(r=>jQuery.ajax({url:u,type:'POST',data:post," \
               "success:t=>r(String(t)),error:x=>r('ERRHTTP'+x.status)}));%s})()" % (post, body)
        r = subprocess.run([args.orca, "eval", "--page", args.page, "--expression", expr, "--json"],
                           capture_output=True, text=True, timeout=120)
        d = json.loads(r.stdout)
        res = d.get("result", {}).get("result")
        if res is None:
            raise SystemExit("eval failed: %s" % json.dumps(d.get("error", d))[:300])
        return json.loads(res)

    listing = run_js("const t=await fetchPost('%sarticles.php');"
                     "return JSON.stringify(t.startsWith('ERRHTTP')?{err:t}:"
                     "[...t.matchAll(/openArticle\\('(\\d+)','([^']*)'/g)].map(m=>[m[1],m[2]]))" % BASE)
    if isinstance(listing, dict) or not listing:
        raise SystemExit("article list failed (logged out or wrong MOSYLE_COMPANY_ID?): %s" % listing)
    titles = dict(listing)

    os.makedirs(args.out, exist_ok=True)
    ids = list(titles)
    for i in range(0, len(ids), BATCH):
        batch = ids[i:i + BATCH]
        docs = run_js("const o={};for(const id of %s){o[id]=await fetchPost('%sarticle.php?idarticle='+id)}"
                      "return JSON.stringify(o)" % (json.dumps(batch), BASE))
        for aid in batch:
            html = docs[aid]
            # a logged-out session gets a short redirect script instead of content
            if html.startswith("ERRHTTP") or re.match(r"\s*<script>window\.location", html):
                raise SystemExit("article %s not served: %s" % (aid, html[:80]))
            with open(os.path.join(args.out, "%s.html" % aid), "w") as f:
                f.write(html)
        print("fetched", batch, flush=True)

    with open(os.path.join(REPO, "data", "titles.json"), "w") as f:
        json.dump(titles, f, ensure_ascii=False)
    with open(os.path.join(REPO, "data", "captured.txt"), "w") as f:
        f.write(datetime.date.today().isoformat() + "\n")
    print("WROTE %d articles" % len(titles))


if __name__ == "__main__":
    main()
