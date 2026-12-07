# "Client not found in this agency." occurrences

Product defect: a client the same agency just read is reported missing on a later write, so a project (or content item, invoice or report) that names it fails with 404 `{"error":"Client not found in this agency."}`. It is intermittent; the same call usually succeeds on a retry.

The harness now pages on every occurrence (`run_alert` in runner.py returns level error for it, whatever its history), records the agency id on every event, and lists each occurrence in the run report under "Client reported missing (defect, every occurrence)".

One line per occurrence: timestamp (UTC) | request | role | account | agency id | company | object

- 2026-12-07T23:03:30Z | POST /api/projects | Project Manager | s2x1@agency009.test | ea2785bf-5707-4eb0-8739-c253748ae80d | Oasis Nine | SIM-Oasis-7711 retainer

Older occurrences (earlier on 2026-12-07, before the agency id was recorded) are in the run artifacts of the runs that found them, not here; this list starts from the point the field exists.
