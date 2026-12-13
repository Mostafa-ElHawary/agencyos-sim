#!/usr/bin/env bash
# Commit reports/ back to the repository so the history outlives the Actions cache.
set -euo pipefail

run_id="${1:-unknown}"
# Reports go to their own branch, never to the branch the user merges. main is his
# to merge; a bot commit landing there is the thing he does not want, and it is also
# what made sim/harness and main diverge by report commits every day.
branch="sim/reports"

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
  # sim/reports is created on the first run, so a missing remote branch is normal
  # and is not an error: rebase onto it only when it exists.
  if git fetch --quiet origin "${branch}"; then
    git rebase --autostash --quiet FETCH_HEAD || git rebase --abort || true
  fi
  if git push --quiet origin "HEAD:${branch}"; then
    echo "reports committed and pushed to ${branch} (attempt ${attempt})"
    exit 0
  fi
  echo "push attempt ${attempt} failed, retrying in 5s"
  sleep 5
done

echo "could not push reports after 3 attempts" >&2
exit 1
