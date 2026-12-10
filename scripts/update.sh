#!/usr/bin/env bash
# Re-capture the Mosyle docs, rebuild, check, and (with --publish) commit/tag/push/release.
# Needs: a logged-in mybusiness.mosyle.com tab in Orca's browser, MOSYLE_COMPANY_ID set,
# uv, gh. Without --publish it stops after showing what changed.
set -euo pipefail
cd "$(dirname "$0")/.."

: "${MOSYLE_COMPANY_ID:?set MOSYLE_COMPANY_ID}"
ORCA="${ORCA_CLI_COMMAND:-orca}"
PAGE="${PAGE:-$("$ORCA" tab list --json | jq -r '[.result.tabs[] | select(.url | startswith("https://mybusiness.mosyle.com"))][0].browserPageId // empty')}"
[ -n "$PAGE" ] || { echo "no mybusiness.mosyle.com tab open in Orca (or set PAGE=<id>)"; exit 1; }

uv run python scripts/fetch_from_admin.py --page "$PAGE" --orca "$ORCA"
uv run python scripts/to_md.py --build >/dev/null
uv run python scripts/clean_md.py >/dev/null
uv run python scripts/check_artifacts.py

# captured.txt changes every run; only real content changes count
if [ -z "$(git status --porcelain docs README.md data/titles.json)" ]; then
  git checkout -- data/captured.txt 2>/dev/null || true
  echo "No changes since last capture."
  exit 0
fi
git status --short docs README.md data
[ "${1:-}" = "--publish" ] || { echo "Review the diff, then re-run with --publish (re-fetches) or commit by hand."; exit 0; }

TAG="v$(date +%Y.%m.%d)"
n=0; BASE_TAG=$TAG
while git rev-parse -q --verify "refs/tags/$TAG" >/dev/null || git ls-remote --exit-code --tags origin "$TAG" >/dev/null 2>&1; do
  n=$((n+1)); TAG="$BASE_TAG.$n"
done
git add docs README.md data/titles.json data/nav.yml data/captured.txt
# changelog entry = what changed in docs/ (A added, M changed, D removed); reused as release notes
NOTES=$(mktemp)
{
  echo "## ${TAG#v} (captured $(cat data/captured.txt))"
  echo
  git diff --cached --name-status -- docs ':!docs/index.md' | while read -r st f; do
    case $st in A) w=Added;; D) w=Removed;; *) w=Changed;; esac
    echo "- $w: $(basename "$f" .md)"
  done
  echo
} > "$NOTES"
{ head -4 CHANGELOG.md; cat "$NOTES"; tail -n +5 CHANGELOG.md; } > CHANGELOG.md.new && mv CHANGELOG.md.new CHANGELOG.md
git add CHANGELOG.md
git commit -m "Update Mosyle API docs (captured $(cat data/captured.txt))"
git tag "$TAG"
git push origin HEAD:main "$TAG"
export NO_MKDOCS_2_WARNING=1
uv run --group site mkdocs gh-deploy --force
gh release create "$TAG" --title "${TAG#v}" --notes-file "$NOTES"
