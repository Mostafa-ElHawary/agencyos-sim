#!/usr/bin/env bash
# Commit reports/ back to the repository so the history outlives the Actions cache.
set -euo pipefail

run_id="${1:-unknown}"
# Reports go to their own branch, never to the branch the user merges. main is his
# to merge; a bot commit landing there is the thing he does not want.
branch="sim/reports"

git config user.name "sim-bot"
git config user.email "sim-bot@users.noreply.github.com"

# [SIM-REPORTS-PUSH] The reports commit is built ON the reports branch, not by replaying the
# code history onto it. The old script committed on the checked-out code branch and rebased onto
# sim/reports, which replayed every new code commit onto a branch that never had those files: the
# first code change to touch runner.py or a workflow after the branch was created conflicted
# (add/add), the rebase aborted, and the daily job went red without losing any report. This way
# the reports branch only ever gains reports.
tmp="$(mktemp -d)"
cp -a reports "$tmp/reports"

if git fetch --quiet origin "$branch"; then
  git checkout --quiet -B "$branch" FETCH_HEAD
else
  # sim/reports is created on the first run, so a missing remote branch is normal.
  git checkout --quiet --orphan "$branch"
  git rm -rq --cached . >/dev/null 2>&1 || true
fi

# keep every earlier run's report: the branch checkout above already carries them,
# so merge this run's files in instead of replacing the whole tree
mkdir -p reports
cp -a "$tmp/reports/." reports/
rm -rf "$tmp"

git add -f reports
if git diff --cached --quiet; then
  echo "no report changes to commit"
  exit 0
fi

git commit -q -m "sim reports: run ${run_id} [skip ci]"
for attempt in 1 2 3; do
  if git push --quiet origin "HEAD:${branch}"; then
    echo "reports committed and pushed to ${branch} (attempt ${attempt})"
    exit 0
  fi
  echo "push attempt ${attempt} failed, retrying in 5s"
  sleep 5
done

echo "could not push reports after 3 attempts" >&2
exit 1
