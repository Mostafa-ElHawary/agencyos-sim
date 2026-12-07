#!/usr/bin/env bash
# Commit reports/ back to the repository so the history outlives the Actions cache.
set -euo pipefail

run_id="${1:-unknown}"
branch="${GITHUB_REF_NAME:-main}"

git config user.name "sim-bot"
git config user.email "sim-bot@users.noreply.github.com"
# .gitignore ignores run/report JSON by name at the repo root; reports/ must
# keep them, so force-add the report tree only.
git add -f reports

if git diff --cached --quiet; then
  echo "no report changes to commit"
  exit 0
fi

git commit -m "sim reports: run ${run_id} [skip ci]"

for attempt in 1 2 3; do
  if git pull --rebase --autostash --quiet origin "${branch}" && git push --quiet; then
    echo "reports committed and pushed (attempt ${attempt})"
    exit 0
  fi
  echo "push attempt ${attempt} failed, retrying in 5s"
  sleep 5
done

echo "could not push reports after 3 attempts" >&2
exit 1
