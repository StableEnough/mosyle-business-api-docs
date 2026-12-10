# AGENTS.md: Mosyle API docs mirror

Markdown mirror of the 33 Mosyle MDM "API Business" help articles, captured
from the Business admin UI (mybusiness.mosyle.com) on 2026-12-10.
`docs/` and `README.md` are GENERATED; regenerate with the pipeline below,
never hand-edit.

Any AI coding agent can work in this repo (omp, Codex, Claude Code, etc.):
the pipeline is plain python/bash.

## Layout

| Path | What |
|---|---|
| `docs/NN-slug.md` | 33 article markdown files, numbered in doc order (01-first-steps … 33-mosyle-logs-stream) |
| `README.md` | generated index, grouped by category |
| `data/titles.json` | article id → title map (from the articles list) |
| `data/raw/<id>.html` | raw captured article HTML (source of truth) |
| `scripts/to_md.py` | HTML → markdown generator (`--build` rebuilds all + README) |
| `scripts/clean_md.py` | fence-aware post-pass: repairs conversion artifacts in docs/ |
| `scripts/check_artifacts.py` | gate: flags anything clean_md.py would fix; exit 1 on hits |
| `scripts/fetch_from_admin.py` | pulls window.__docs batches from a logged-in admin page |

## Regenerate docs

```bash
uv run --with beautifulsoup4 --with html2text python scripts/to_md.py --build
uv run python scripts/clean_md.py
uv run python scripts/check_artifacts.py
```

`to_md.py --build` OVERWRITES docs/ and README.md with uncleaned output.
Always run clean_md.py and check_artifacts.py after it.
Set `MOSYLE_REPO=<dir>` to redirect all scripts at a different checkout.

## Re-fetch from Mosyle (read-only, user's browser session)

The docs are not downloadable anonymously; they live behind the admin UI.
Capture method (validated 2026-12-10):

1. The user is logged in to https://mybusiness.mosyle.com in their own Chrome.
2. You need any channel that can run JavaScript on that page. Verified default:
   the Orca CLI: `orca tab list --json` finds the page id, `orca eval --page
   <id> --expression '<js>'` runs the snippet. Any other JS-eval channel
   (CDP, a browser MCP tool, the devtools console) works identically: run the
   snippet below, then read back `window.__docs`. Navigation is optional: a
   valid admin session is enough (verified from the dashboard root,
   2026-12-10). If you do navigate, stay read-only (Organization →
   Integrations → Mosyle API Integration).
3. Populate `window.__docs` via jQuery (ids from data/titles.json):

```js
(async () => {
  const ids = [/* paste ids from data/titles.json */];
  window.__docs = {}; window.__errs = [];
  for (const id of ids) {
    const html = await new Promise(res => jQuery.ajax({
      url: 'screens/scules/mdm/api/article.php?idarticle=' + id,
      type: 'POST',
      data: 'usertab_current_os=mac&usertab_current_idcompany=<your-company-id>',
      success: t => res(t),
      error: x => res('ERRHTTP' + x.status),
    }));
    if (String(html).startsWith('ERRHTTP')) window.__errs.push(id + ':' + html);
    else window.__docs[id] = html;
  }
  return JSON.stringify({ done: Object.keys(window.__docs).length, errs: window.__errs });
})()
```

4. `python scripts/fetch_from_admin.py --page <page-id>` (Orca page id from
   `orca tab list --json`) → writes data/raw/. The script only batches the
   snippet above through the Orca CLI; with a different channel, run the
   snippet and save `window.__docs` to data/raw/<id>.html yourself.
5. If the article list changed, update data/titles.json (list endpoint:
   POST `screens/scules/mdm/api/articles.php`, same POST data) and add new ids
   to ORDER/CATEGORIES in scripts/to_md.py.

### Hard-won rules (do not violate)

- article.php/articles.php answer GET or plain fetch with a 45-char redirect
  script; they only serve content to jQuery $.post with the two POST params
  above, from a valid admin session (any mybusiness.mosyle.com page with the
  session cookies works; the API integration page is the canonical home).
- The article.php response can contain `<script>window.location.href="./"</script>`.
  NEVER insert response HTML into the DOM: it navigates the admin page and
  logs the user out. Store it in a JS variable only (window.__docs pattern).
- Postman collection (admin login): https://mybusiness.mosyle.com/downloads/api-docs/API%20Business.json

## API facts (from the docs)

- Base URL: https://businessapi.mosyle.com/v1 (API logs stream: businessapilogs.mosyle.com/v1)
- Auth: POST /v1/login {username, password, totp?} → {token, refresh_token} (JWT, short expiry)
- All endpoints need `Authorization: Bearer <token>`; most are POST with JSON bodies.
- Article ids: 4,18,6,7,8,37,27,38,40,34,51,32,43,44,45,46,48,50,19,21,20,22,23,24,25,26,33,35,36,39,52,53,47