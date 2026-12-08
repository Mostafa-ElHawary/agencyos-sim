# Soak handover

Written 2026-12-07 23:40 Cairo by the task agent that built this harness. That agent expires 2026-12-08 15:38 Cairo, and its hourly wake dies with it. Read this before touching anything.

## Status right now (read this first)

- The GitHub cron has NEVER fired. From the moment it landed on main (16:07Z) through five hourly boundaries (17:00Z, 18:00Z, 19:00Z, 20:00Z, 21:00Z) the workflow recorded zero runs with `event=schedule`, while every dispatch ran green.
- Two registration levers were tried and both did nothing: disable then enable through the API (204/204, the record's updated_at moved to 19:11:35Z), and an empty commit `22a0b96 re-register schedule` pushed to main. Do not spend more time on registration attempts. It is GitHub's side.
- Consequence: every hourly soak is a manual dispatch. That is the normal operating mode until a real `event=schedule` run appears in the list.
- `SIM_COVER` is `rotate` and must stay there until Main says PhotoCraft is wrapped and gives the go for ten companies.

## Repo and workflow

- Repo `Mostafa-ElHawary/agencyos-sim`, default branch `main`, public.
- Workflow `sim`, id `443862568`, file `.github/workflows/sim.yml`.
- Job `burst` is the soak. Its hourly step is named "Scheduled soak (hourly)" and only runs when `github.event.schedule` is `0 * * * *`; a dispatch runs the "Live soak" step instead.
- Job `daily` runs on cron `10 5 * * *` (07:10 Cairo) and is the only job that commits.
- Concurrency group `sim-burst` with `cancel-in-progress: false`: a second dispatch queues behind the running one instead of overlapping it.
- The state directory rides in the Actions cache (key `sim-state-<run id>`, `restore-keys: sim-state-`). It carries the run history that the ramp and the previous-run comparison read. If that cache is lost, the ramp falls back to its 200 baseline.

## The hourly dispatch (manual, every hour at :02 Cairo)

```bash
T=$(cat <vault path>)          # see Vault items below
curl -s -X POST -H "Authorization: Bearer $T" -H "Accept: application/vnd.github+json" \
  https://api.github.com/repos/Mostafa-ElHawary/agencyos-sim/actions/workflows/443862568/dispatches \
  -d '{"ref":"main","inputs":{"mode":"live","duration":"240","max_requests":"600","workers":"6","profile":"workday"}}'
```

The vault file lands in the workspace box, not the tools box, so every GitHub call is curl from the workspace box. Delete the copy when the check is done. A run takes two to four minutes; the 60-request budget usually exhausts before the 240 s window.

Check for a scheduled run first, every hour:

```text
GET /repos/Mostafa-ElHawary/agencyos-sim/actions/workflows/443862568/runs?event=schedule&per_page=5
```

If `total_count` is above 0, GitHub is finally firing: report that run's id, created_at, conclusion and notion status, and stop dispatching.

## The wake

The hourly dispatch is driven by wake `wakeschedule-01M98YSES58ANAS3Q9W2JYMH20`, cron `2 * * * *` (every hour at :02 Cairo), threshold 5 minutes. It dies with its task agent, so a replacement agent must create its own with this prompt:

```text
Hourly soak slot (agencyos-sim). Do these in order.

1. GitHub token: tools vault write-file --name "GitHub token (AgencyOS PRs)" --key password
   --return-channel whatsapp --json, then from the workspace box use the returned path with
   curl against api.github.com (delete the copy when done).

2. Look for a scheduled run: GET /repos/Mostafa-ElHawary/agencyos-sim/actions/workflows/
   443862568/runs?event=schedule&per_page=5. If any run has event "schedule": report the
   first one's id, created_at and conclusion, plus whether its run.json showed notion status
   200, then stop dispatching and delete this wake.

3. If there is still no scheduled run: dispatch this hour's soak with the body above, poll it
   to completion, read the artifact sim-run-<id>/run.json, and report the run id, conclusion,
   requests/writes/errors, budget vs budget_from_curve, workers, row_counts and notion
   status. A few lines only: say what is new or wrong.
```

## The one switch (ten companies)

`SIM_COVER` is a repo Actions variable read by the scheduled step, and `cover` is the matching dispatch input. `rotate` (current) drives a slice of the ten companies per run, sized by the budget. `all` drives every company in every run. Switching is one API call, no commit:

```bash
PUT /repos/Mostafa-ElHawary/agencyos-sim/actions/variables/SIM_COVER
{"name":"SIM_COVER","value":"all"}
```

Measured at ten companies (dispatch 47901101391, 2026-12-07): 220 requests, 90 writes, 10 episodes, 211 s wall at 4 workers, p50 403 ms, p95 601 ms, no 429 and no 5xx, Notion 200. The budget floor scales to 22 requests per company (220 for ten); the workday curve cannot lift it above that until the row count roughly doubles, and the ramp raises the ceiling to its 600 cap as rows grow. Per hour that is 220 requests and about 90 writes, so about 5,280 and 2,160 a day. Today's rotate profile is 60 requests and about 21 writes an hour.

## Notion

- Page id `42f4ae42-06f8-81ee-85ca-fdba08667cd4`, https://app.notion.com/p/AgencyOS-simulation-reports-42f4ae4206f881ee85cafdba08667cd4
- Every live run appends one `heading_3` "SIM run <id>" plus the report body: summary lines, a per-company table when more than one company ran, module totals, per-endpoint latency against the previous run, status mix, failures, row counts and host limits. One block per run, not one per company.
- The page must be shared with the integration, or the append returns 404 object_not_found while the run itself still succeeds. `run.json` carries `notion: {"status": 200}` when it landed.

## Vault items (never printed, never committed)

- `GitHub token (AgencyOS PRs)`: pushes to agencyos-sim and calls api.github.com. `tools vault write-file --name "GitHub token (AgencyOS PRs)" --key password --return-channel whatsapp --json`, use the returned path from the workspace box, delete the copy afterwards.
- `Notion integration token (sim reports)`: read the page blocks. Same procedure.
- Repo secrets already set: BREVO_API_KEY, NOTION_PAGE_ID, NOTION_TOKEN, REPORTS_SENDER, SIM_PASSWORD. `SLACK_WEBHOOK_URL` is still absent, so a failed run only reaches the workflow summary; the Notion append still happens.

## Reading a run

```bash
GET  /repos/Mostafa-ElHawary/agencyos-sim/actions/runs/<id>/artifacts
curl -sL -H "Authorization: Bearer $T" -o a.zip .../actions/artifacts/<artifact id>/zip
unzip -q a.zip -d out     # out/<UTC date>/<run id>/{run.json,run-report.md,narrative.md,alert.json,meta.json}
```

`run.json` fields worth reading: `cover`, `budget`, `budget_floor`, `budget_from_curve`, `weight`, `workers`, `ramp`, `mix_episodes`, `agencies_touched`, `row_counts`, `row_counts_partial`, `row_counts_source`, `notion`, `alert`, `summary`, `events`.

## Known-good responses, and what is a regression

- `403 FORBIDDEN` with a `permission` field, on a persona that should not hold it: a role refusal, expected, narrated in the report, does not page.
- `409` on `POST /api/projects/{id}/members`: the member is already on the project, idempotent.
- `400` "The total hours for one day cannot exceed 24" on a time entry: the harness logging past a real cap, expected.
- The DateTime offset defect was fixed and served from 2026-12-07 18:53 EET (main af4945900). A 500 on `POST /api/content`, `POST /api/finance/invoices` or `POST /api/finance/expenses` after that moment is a regression and should page.
- Row counts come from the app's list endpoints because the workflow has no database credentials. `/api/finance/invoices` answers with a fixed 10-row page and ignores page and pageSize, so its count is a lower bound shown as `>=` and kept out of the total.

## Open questions for the user

- The permission model: an Account Manager lacks `projects.update` and `content.publish`, a Copywriter lacks `projects.create` and `projects.update`, a Finance Manager lacks `content.view`, and `hr.view` is granted but `GET /api/hr/employees` still answers 403.
- Whether invoice and expense counts can be exposed with a real total instead of a fixed page.

## The same document on Notion

This page is also published in Notion, under the simulation reports page: https://app.notion.com/p/Soak-handover-42f4ae4206f881028e08c6b2b1516ed2

## The four modules added on 2026-12-08

The hourly mix never touched client portal, billing, notifications or HR. Each is now its own episode, run per company, and each call carries an expectation the report prints:

| module | what it calls | persona |
|---|---|---|
| portal | portal me, requests, one request, a comment, approvals, tasks, portal invoices, the access list | the company's Client |
| billing | subscription state, overview, usage, seats, plans, modules, then the settings read, update, restore and verify | Owner |
| notifications | the list, the unread count, mark one read, and the assertion that this run's writes produced a notification | Owner |
| hr | employees, settings, leaves, attendance, then hr.view granted to a persona and the same read again | Owner, then the persona |

`SIM_MODULES` (repo variable, or `--modules`) picks the cost: `rotate` (default) gives each company one module per run, `all` gives every module to every company the run drives, `off` stops it.

Measured request counts, whole run: baseline 62; `rotate` 98 (budget floor 93, 127 s); `all` 163-166 (budget 162, 139-156 s). Per company per module: portal 6-8, billing 11, hr 5, notifications 4. The module pass runs before the profile episodes, and the notification episodes run after them with their budget reserved, because the notification assertion needs the mix's writes to exist.

Not covered, by policy, and printed as such in every report: anything that would charge, change the plan, change auto-renew or redeem a coupon. There is no payment-method read endpoint to call.

The known HR defect (`hr.view` granted, `/api/hr/employees` still 403) did not reproduce on 2026-12-08 00:16Z: a Project Manager granted hr.view got 200 on the same call. The episode keeps the check, so the day it comes back it shows up as a mismatch.

## Permission matrix (`.github/workflows/matrix.yml`)

Twice a day, 06:20 and 18:20 Cairo, on its own concurrency group: one agency (rotating), every role in it, 30 endpoints, one line per role-endpoint pair. The expected answer comes from the permissions the app itself reports for that user through `/api/identity/context`: a role holding the endpoint's permission must get 200, a role without it must get 403, `any` means any signed-in user, `client` means a Client-role user only. A new mismatch exits non-zero; `/api/hr/employees` is on the known list so the detector does not cry wolf.

First runs found: Finance Manager holds `tasks.view` and `content.view` in its own permission list, and `GET /api/tasks` and `GET /api/content/kanban` answer 403 for that role while Project Manager, Account Manager and Designer with the same permissions get 200. That is a permission the app reports and does not honour, and it is the only mismatch left once the oracle was corrected.

Two oracle corrections the matrix forced on itself: staff may read the portal request and approval lists and the agency subscription, so those are `any`; a client's invoice access comes from the flags on its own portal profile (`canViewInvoices`), not from its role; and mentions is staff-only. Request counts: 411 requests / 238 s for a 10-role agency, 187 / 99 s for a 4-role one.
