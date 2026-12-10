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
| `scripts/fetch_from_admin.py` | fetches list + articles from a logged-in admin page into data/ |
| `scripts/update.sh` | one-shot: fetch, build, clean, check, optionally publish |

## Secret scanning

betterleaks runs in `.githooks/` (pre-commit: staged changes; pre-push: full history),
config in `.betterleaks.toml` (allowlists the placeholder values used in examples).
Enable per checkout: `git config core.hooksPath .githooks`. Never put real tokens in docs.

## Regenerate docs

```bash
uv run python scripts/to_md.py --build
uv run python scripts/clean_md.py
uv run python scripts/check_artifacts.py
```

`to_md.py --build` OVERWRITES docs/ and README.md with uncleaned output.
Always run clean_md.py and check_artifacts.py after it.
Set `MOSYLE_REPO=<dir>` to redirect all scripts at a different checkout.

## Re-fetch from Mosyle (read-only, user's browser session)

The docs live behind the admin UI. The user must be logged in to
https://mybusiness.mosyle.com in a tab of Orca's browser and export
`MOSYLE_COMPANY_ID` (the `usertab_current_idcompany` value the admin UI sends;
never commit it).

```bash
MOSYLE_COMPANY_ID=<id> scripts/update.sh            # fetch, rebuild, check, show diff
MOSYLE_COMPANY_ID=<id> scripts/update.sh --publish  # also commit, tag vYYYY.MM.DD, push, release
```

If `to_md.py` reports ORDER/CATEGORIES out of sync, a new article appeared:
add its id and slug to ORDER and CATEGORIES in scripts/to_md.py, then re-run.
Any other JS-eval channel works if you port `fetch_from_admin.py`'s two
requests (articles.php list, article.php?idarticle=<id>), both jQuery POSTs
with `usertab_current_os=mac&usertab_current_idcompany=<id>`.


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