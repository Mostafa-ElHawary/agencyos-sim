# agencyos-sim

A company-workflow simulation for the AgencyOS test server. Two real agencies
from the seeded dataset use the product the way people do: projects get opened,
tasks get assigned and finished, content goes to review and gets approved,
invoices are issued and paid, time is logged. The point is that data keeps
growing, so performance problems show up here before a customer finds them.

One runner, one scenario file per company. Adding a third company is a new
JSON file, not new code.

## Modes

| mode | what it does |
|---|---|
| `seed` | creates a bounded slice of company data as fast as is safe (`--cap`) |
| `live` | one burst of realistic activity, shaped by the daily curve |
| `probe` | timed read scenarios only: dashboard, lists, kanban, invoices, reports |
| `reset` | removes everything tagged `SIM` |
| `report` | builds the daily report from stored history and delivers it |

```bash
python runner.py --mode seed  --all-scenarios --cap 40
python runner.py --mode live  --all-scenarios --workers 10 --duration 300
python runner.py --mode probe --all-scenarios --rounds 2
python runner.py --mode reset --all-scenarios
python runner.py --mode report --hours 24 --print-markdown
```

## The daily weight curve

Activity follows a working day in Africa/Cairo, not a flat rate:

```
00-05  0.02   overnight, near zero
06     0.15
07     0.40
08-11  1.00   heaviest
12     0.55   lunch
13-16  0.70   moderate afternoon
17-20  0.45 -> 0.10
21-23  0.06 -> 0.03
```

`weight_for()` interpolates it minute by minute. A burst multiplies its worker
count and its request budget by the current weight, and a weight below 0.05
skips the burst entirely. As more companies are added the same curve scales
with them, so pressure lands in the hours it lands in reality.

## Concurrency

`--workers` runs that many episodes at the same instant: peak means many
personas acting together, not one loop walking slowly. Default 10, hard cap 50.
`--min-interval` keeps each worker from hammering the server.

## Safety on the free test server (256 MB)

Defaults are deliberately small: 10 workers, 120 requests per burst, 1.2 s
between a worker's requests. `--max-requests` is a hard budget for the burst.

**Soak and peak are different tools.** This runner is a soak: it measures
degradation as data grows, across days. A true simultaneous-login load test
(1000 companies at once) is a separate exercise and must never be pointed at
the test server without a deliberate decision to do so.

## Cold starts

The free plan sleeps the site after three hours idle, and the first request
after sleep takes seconds. Every burst begins with a cheap warm-up request. If
it takes 2.5 s or more the burst is flagged `cold_start` in the history, and
that sample is excluded from the endpoint percentiles, so p50/p95/p99 describe
the server awake. Cold-start counts are reported separately.

## What it creates, and how reset finds it

Every row is tagged `SIM` in the fields the API exposes:

- projects, tasks: `tags = SIM`, names/titles prefixed `SIM-`
- content items: title prefixed `SIM-`
- invoices: `notes` contains `SIM`
- time entries: `description` contains `SIM`
- leads: company name prefixed `SIM-`

`--mode reset` removes what the API lets it remove:

- content items: deleted
- time entries: deleted
- leads: deleted
- tasks: archived (the API has no hard delete for tasks)
- projects: archived
- invoices: cancelled (paid ones are kept as financial history)
- expenses: **left behind** - no delete endpoint exists

It prints a per-company count of everything it removed.

Signup is the one thing the API cannot undo. Registering an owner creates a
person and, on the next call, an agency; there is no delete endpoint for either.
So the runner records every agency the signup story creates in
`signup-artifacts.json` under the state directory, and `--mode reset` deletes
those agencies and their owners straight from the test database, by id, with the
credentials in the vault. That delete refuses when the agency holds any clients,
leads, projects, content, invoices, tasks, contracts or campaigns, so a wrong id
can never take a seeded agency down with it. When the ledger ends up empty, the
file is removed.

`--only-signup` and `--only-cycle` run just that one story. The cycle finishes
well inside a two minute shell call. The signup story can outrun it, because it
waits on the invitation mailbox: when that happens the signup itself has already
been recorded in the ledger, so reset still cleans it up, but the invite leg did
not finish. Read that as unproven, not as a pass.

## The signup leg: what it proves, and what it does not

Proves, on this server:

- `POST /api/identity/auth/register/owner` answers 200 and issues a usable account.
- `POST /api/identity/auth/login` answers 200 with a token and no MFA challenge.
- `POST /api/tenant/agencies` with `country` and `timeZoneId` creates the tenant
  (a `timezone` field instead is a 400).
- `GET /api/identity/context` then reports that tenant, role `Owner`, and its
  permission set.

Does not prove:

- Email verification. This server has no email sender, so registration answers
  with `devUnverifiedSignup: true` and a message that says in plain words the
  account was created already verified and this path cannot run in production.
  That is the DEV MODE path. A later reader must not take it for the production
  one, and a green signup story says nothing about the verification mail.
- Anything about the invitation accept leg: with `@*.test` addresses there is no
  mailbox to read the token from, so that step is reported as blocked.

## Reports

`--mode report` reads the stored history and produces:

- per-endpoint p50/p95/p99, error rate, request count (cold starts excluded)
- day-over-day delta per endpoint (today's 24 h against the previous 24 h)
- the 10 slowest endpoints by p95
- every new error fingerprint (endpoint, status, error code) that did not appear
  before the window, with a scrubbed response excerpt
- alerts: a p95 that doubled against the previous day, or any new error

Alerts are also sent immediately from a live burst, not only in the daily mail.

Reports never contain access tokens, passwords or full response bodies; every
string that reaches a report passes through `scrub()`.

### Delivery

No new paid service. The daily report goes out as an email from the user's own
free Brevo account (`BREVO_API_KEY`, `REPORTS_EMAIL`, `REPORTS_SENDER`), with an
optional Slack incoming webhook (`SLACK_WEBHOOK_URL`) and always into the
workflow run summary. If the mail secrets are absent the run still completes and
the report lands in the run summary.

History rides in the Actions cache (one entry per run, restored by prefix), so
there is no database and no third service to keep alive.

## Repo secrets

| secret | required | what it is |
|---|---|---|
| `SIM_PASSWORD` | yes | shared password of the seeded test accounts |
| `BREVO_API_KEY` | for the daily mail | Brevo transactional API key |
| `REPORTS_EMAIL` | no | where the report goes (default: the owner's Gmail) |
| `REPORTS_SENDER` | with Brevo | a verified sender address in Brevo |
| `SLACK_WEBHOOK_URL` | no | Slack incoming webhook for the same report |
| `SIM_BASE_URL` | no | defaults to the test site |

Nothing secret is in the code or in the scenario files. Persona emails are the
fictional `.test` addresses from the accounts sheet; the password is not.

## Schedule

`.github/workflows/sim.yml`

- `10 5 * * *` - the daily report only (05:10 UTC, 07:10 Cairo)
- everything else is manual: dispatch the workflow with `mode=live` for a soak,
  or `mode=probe`, `mode=seed`, `mode=reset`

There is no repeating burst cron. A soak runs for as long as the dispatch asks
(`soak_minutes`, 60 by default) and then stops, so the test site only carries
company activity while a run is in flight.

GitHub can delay scheduled runs under load; the runner records the real start
time of every run, not the scheduled one.

## Layout

```
runner.py                       one runner: all modes
scenarios/nile-and-co.json      company 1 personas and flow
scenarios/cairo-canvas.json     company 2 personas and flow
.github/workflows/sim.yml       15-minute burst + daily report
```

## Report history

Every daily report, and every burst run that raises an alert, is written into
the repository so the history outlives the Actions cache:

```
reports/<YYYY-MM-DD>/<run-id>/
  report.md        the daily report as markdown
  report.json      the raw report object the markdown was built from
  alert.md         alert snapshot, written whenever the stored history has alerts
  alert.json       the raw report behind alert.md
  run.json         what the live burst did in that run
  probe.json       what the read probe did in that run
  meta.json        run id, run number, event, mode, commit sha, file list, alerts
```

`scripts/publish_report.py` collects the files, and `scripts/commit_reports.sh`
commits them as `sim-bot`. Quiet bursts without alerts stay in the cache only,
so the repository gets one commit per day plus one per alert run.
