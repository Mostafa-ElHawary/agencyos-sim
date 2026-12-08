# "Client not found in this agency." occurrences

Product defect: a client the same agency just read is reported missing on a later write, so a project (or content item, invoice or report) that names it fails with 404 `{"error":"Client not found in this agency."}`. It is intermittent; the same call usually succeeds on a retry.

The same client id is affected on both paths. A create that names it can be refused with 404 `{"error":"Client not found in this agency."}` while the agency's own client list still carries it, and a plain `GET /api/crm/clients/{id}` for it can answer 404 in the same run in which a create naming that id succeeds. Both are the defect: the agency holds the client, the read and write paths disagree about it.

Every create that names a client (project, invoice, seed invoice) reads that client back in the same run and records the status the app gives it. The run report carries one line per create under "Client read-back", and a refused create is labelled PRODUCT DEFECT (the client reads back Active, or is listed but cannot be read by id) or stale id (it reads back Inactive, Archived, or an id the list no longer carries).

A 404 on the read-back itself is not treated as a status. The harness asks the app for the client list again and checks whether the id is still in it: `readback-404-listed` means the agency lists the client but cannot serve it by id, and that pages as the defect; `readback-404-unlisted` means the client is really gone, which is our own stale id and is logged only.

Paging: `run_alert` returns a level-error alert when any create was refused as missing and the read-back does not explain it as Inactive, Archived or unlisted, and also when any read-back 404s for an id the agency's list still contains, whether or not a create was involved. If a run has no read-back at all, the old rule applies and any occurrence pages.

The harness also refuses to reuse a cached client id: the client list is filtered to Active rows and the id is re-checked against a freshly read list right before the create.

## Occurrences in tonight's artifacts

One line per occurrence, read/write pairs kept together. Times are UTC.

| time | module | method and path | client id | role | agency id | company | evidence |
|---|---|---|---|---|---|---|---|
| 2026-12-07T23:03:30Z | projects | POST /api/projects -> 404 `{"error":"Client not found in this agency."}` | not recorded (that harness build did not log the request body) | Project Manager s2x1@agency009.test | not recorded (that build did not log it) | Oasis Nine | GET /api/crm/clients -> 200 at 23:03:28.9Z, the list the id came from; project SIM-Oasis-7711 retainer |
| 2026-12-08T00:04:13Z | crm | GET /api/crm/clients/{id} -> 404, traceId 00-6092b29f362c88a32995be0396be89de-8817e18572796738-00 | a6d7b3d4-428a-402a-96bf-945178e9299e | Project Manager s2x1@agency007.test | 682da470-68f7-4c7f-a4e1-b6e03cb16cc7 | Sahara Studio | POST /api/projects with that same clientAccountId -> 200 at 00:04:13.0Z, project SIM-Sahara-5303 retainer |

The second row is the pair to hand to whoever chases this: one client, the read fails and the write succeeds inside the same second, same token, same agency.

Runs checked: 47782832372, 47802410775, 47887210709, 47888010620, 47899474319, 47901101391, 47906776190, 47918368235, 47929714761, 47940412011, 47950124103. Those are the artifacts still on disk; earlier occurrences on 2026-12-07 came from runs whose artifacts were pruned, and the fields above did not exist in that harness build.
