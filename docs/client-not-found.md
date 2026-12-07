# "Client not found in this agency." occurrences

Product defect: a client the same agency just read is reported missing on a later write, so a project (or content item, invoice or report) that names it fails with 404 `{"error":"Client not found in this agency."}`. It is intermittent; the same call usually succeeds on a retry.

Every create that names a client (project, invoice, seed invoice) now reads that client back in the same run and records the status the app gives it. The run report carries one line per create under "Client read-back", and a refused create is labelled either PRODUCT DEFECT (the client reads back Active) or stale id (it reads back Inactive, Archived or gone).

Paging follows the read-back: `run_alert` returns a level-error alert only when the client reads back Active, because that is the real defect. An archived or missing client is our own stale id: logged, not paged. If a run has no read-back at all, the old rule applies and any occurrence pages.

The harness also refuses to reuse a cached client id: the client list is filtered to Active rows and the id is re-checked against a freshly read list right before the create.

One line per occurrence: timestamp (UTC) | request | role | account | agency id | company | object

- 2026-12-07T23:03:30Z | POST /api/projects | Project Manager | s2x1@agency009.test | ea2785bf-5707-4eb0-8739-c253748ae80d | Oasis Nine | SIM-Oasis-7711 retainer

Older occurrences (earlier on 2026-12-07, before the agency id was recorded) are in the run artifacts of the runs that found them, not here; this list starts from the point the field exists.
