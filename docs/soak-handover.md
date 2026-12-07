# Soak handover

Written 2026-12-07 21:40 Cairo, by the task agent that built this harness. It expires
2026-12-08 15:38 Cairo. This file is what a fresh agent needs to keep the soak running.

## What runs

- Repo `Mostafa-ElHawary/agencyos-sim`, default branch `main`, public.
- Workflow `sim`, id `443862568`, path `.github/workflows/sim.yml`.
  - `burst` job: the soak. Hourly cron `0 * * * *` runs the step "Scheduled soak (hourly)";
    a `workflow_dispatch` runs the "Live soak" step instead.
  - `daily` job: cron `10 5 * * *` (07:10 Cairo), the daily rollup that commits.
- Per-run output: `reports/<UTC date>/<run id>/run-report.md`, uploaded as the workflow
  artifact `sim-run-<run id>`, appended to the Notion page, and printed into the step summary.
- Notion page: id `42f4ae42-06f8-81ee-85ca-fdba08667cd4`,
  https://app.notion.com/p/AgencyOS-simulation-reports-42f4ae4206f881ee85cafdba08667cd4

## The one switch

`SIM_COVER` is a repo Actions variable read by the scheduled step, and `cover` is the
matching dispatch input. `rotate` (default) drives a slice of the ten companies per run,
sized by the budget. `all` drives every company in every run.

Switch with one API call, no commit:

    PUT /repos/Mostafa-ElHawary/agencyos-sim/actions/variables/SIM_COVER   {"name":"SIM_COVER","value":"all"}

Measured at ten companies (2026-12-07, dispatch 47901101391): 220 requests, 90 writes,
10 episodes, 211 s wall at 4 workers, p50 403 ms, p95 601 ms, no 429 or 5xx.
The budget floor scales to 22 requests per company, so 220 for ten; the workday curve
cannot lift it above that until the row count roughly doubles.

## Vault items (never printed, never committed)

- `GitHub token (AgencyOS PRs)`: pushes to agencyos-sim and calls api.github.com.
  Copy it with `tools vault write-file --name "GitHub token (AgencyOS PRs)" --key password
  --return-channel whatsapp --json`, use the returned path from the workspace box, delete
  the copy when done. The `tools` box cannot reach it, so GitHub calls are made with curl
  from the workspace box.
- `Notion integration token (sim reports)`: read the page blocks. Same procedure.
- Repo secrets already set: BREVO_API_KEY, NOTION_PAGE_ID, NOTION_TOKEN, REPORTS_SENDER,
  SIM_PASSWORD. `SLACK_WEBHOOK_URL` is still absent, so a failed run only reaches the
  workflow summary.

## Each hourly check

1. Look for a scheduled run:
   `GET /repos/Mostafa-ElHawary/agencyos-sim/actions/workflows/443862568/runs?event=schedule&per_page=5`
2. If one exists: report its id, created_at, conclusion, the hourly step, the artifact's
   `run.json` (budget, workers, row_counts, notion) and whether the Notion block landed.
   Then stop dispatching.
3. If none: dispatch the hour's soak, then read the artifact:

    POST /repos/Mostafa-ElHawary/agencyos-sim/actions/workflows/443862568/dispatches
    {"ref":"main","inputs":{"mode":"live","duration":"240","max_requests":"600","workers":"6","profile":"workday"}}

## Cron history

The cron was added to main at 16:07-16:08Z on 2026-12-07 and never fired for three hours.
GitHub's workflow record stayed frozen at its creation time (08:13Z) while the file changed
five times, so GitHub was scheduling from a stale copy that had only `workflow_dispatch`.
Disabling and re-enabling the workflow through the API refreshed the record (updated_at
moved to 19:11:35Z). If the schedule goes quiet again, that is the first thing to check:
compare the workflow record's `updated_at` with the last commit that touched the file.

## Open questions

- The permission model: an Account Manager lacks `projects.update` and `content.publish`,
  a Copywriter lacks `projects.create` and `projects.update`, and `hr.view` is granted but
  `GET /api/hr/employees` still answers 403. Waiting on the user.
- Invoice and expense row counts are lower bounds: `/api/finance/invoices` answers with a
  fixed 10-row page and ignores page and pageSize.

## Switch state

SIM_COVER is `rotate` and stays there until Main says PhotoCraft is wrapped and gives the
go. Then flip it to `all` in one call and report the first scheduled run after that.

## The hourly wake

Wake id `wakeschedule-01M98YSES58ANAS3Q9W2JYMH20`, cron `2 * * * *` (every hour at :02
Cairo), threshold 5 minutes. It was created by the task agent that expires 2026-12-08
15:38 Cairo, so a fresh agent must create its own with the same prompt:

    Hourly soak slot (agencyos-sim). Do these in order.

    1. GitHub token: tools vault write-file --name "GitHub token (AgencyOS PRs)" --key
       password --return-channel whatsapp --json, then from the workspace box use the
       returned path with curl against api.github.com (delete the copy when done).

    2. Look for a scheduled run: GET /repos/Mostafa-ElHawary/agencyos-sim/actions/
       workflows/443862568/runs?event=schedule&per_page=5. If any run has event
       "schedule": report the first one's id, created_at and conclusion, plus whether its
       run.json showed notion status 200, then stop dispatching and delete this wake.

    3. If there is still no scheduled run: if no "re-register schedule" empty commit has
       been made, make one and push it; dispatch this hour's soak with the body above;
       poll to completion; read the artifact run.json; report the run id, conclusion,
       requests/writes/errors, budget vs budget_from_curve, workers, row_counts and notion
       status. A few lines only: say what is new or wrong.

## Dispatch recipe

    T=$(cat <vault path>)
    curl -s -X POST -H "Authorization: Bearer $T" -H "Accept: application/vnd.github+json" \
      https://api.github.com/repos/Mostafa-ElHawary/agencyos-sim/actions/workflows/443862568/dispatches \
      -d '{"ref":"main","inputs":{"mode":"live","duration":"240","max_requests":"600","workers":"6","profile":"workday"}}'

The vault file lands in the workspace box, not the tools box, so every GitHub call is curl
from the workspace box. Delete the copy when the check is done.
