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

## 2026-12-08, build cbaec57e9: the miss is intermittent and the failing set rotates

First read of this on the live server looked like two bad rows in Dune & Dot (agency `2da80af3-43b6-4ab3-86ed-e96e8394302a`): `0582a85f-d399-473c-87b6-70fe9aab77c8` (Horus Pharma 17) and `fd9730a4-a26a-4837-8ce5-74c3105be1ed` (Pharaoh Textiles 64) both listed Active, both 404 on the read, both refused by `POST /api/projects` with 400 `{"detail":"ClientAccountId does not exist in this agency."}`. That reading was wrong. The rows are fine; the read misses.

Same session, one login, one bearer token (role Owner), `X-Agency-Id: 2da80af3-...` on every call, no `X-Workspace-Id`:

| what | result |
|---|---|
| `GET /api/crm/clients/0582a85f`, six tries | 200, 200, 404, 200, 404, 200 |
| the same call, forty tries | 4 x 404 at random positions, every call ~0.6s |
| `GET /api/crm/clients/fd9730a4`, six tries | 200 x 6 |
| an id that does not exist, six tries | 404 x 6 (a real miss is stable, so this is not that) |
| `POST /api/projects` with `clientAccountId=0582a85f`, four tries | 200 x 4, four project numbers |
| all 64 listed Active ids, two sweeps | 12 ids failed at least once |
| retry of the failures | `07992486` 404, 404, 200; `76747b96` 200, 404, 200; `5d86b7d8` 200, 200, 404 |

Per-read failure rate across these runs is roughly 10 to 19 percent. The list itself (`?page=1&pageSize=200`) always carries both rows, and a row has no agency or tenant field at all: id, companyName, industry, email, phone, website, taxId, status, accountManagerUserId, portalUserId, healthScore, tags, createdAtUtc, logoUrl, address, country, city, monthlyRevenue, annualRevenue, profitabilityMargin, projectsCount.

The miss answers with `application/problem+json`, title `Not Found`, RFC9110 type; a hit answers `application/json`. No `Server`, no request id, no cache header on either, `Connection: close` both ways. The create validation flips with the same miss: at 14:45 the same `clientAccountId` got the 400, at 14:52 it got 200 four times.

Same shape on the portal: one CLIENT-role token, `/api/crm/client-portal/me` 200 status Active, then identical `POST /api/crm/client-portal/requests` answering 200, 404 `{"error":"CLIENT_NOT_FOUND"}`, 200, 200. Consistent with the double client lookup in `ClientPortalService` (MustClient at :294, NameMapAsync at :317): when the two disagree the caller is told the client does not exist.

Reproducer: `scripts/probe-client-resolution.py` (needs `SIM_PASSWORD`; owner and client logins; `--known` takes the pinned ids). Run it against main and against a branch build and compare the codes.

Soak assertion: `episode_client_resolution` runs every run on the company that run drives. It reads the two pinned ids plus eight of the agency's listed Active ids, retries any miss once, and records a MISMATCH only on two misses in a row, because a real regression fails every read while this defect fails about one in ten. Each line carries the `X-Agency-Id` sent and the shape of a miss (content type, title), so a change in the failure's shape shows up instead of passing silently.

## 2026-12-08, later: what a 404 and an empty list actually mean

The filter as deployed is `CurrentWorkspaceId == null || row.WorkspaceId == CurrentWorkspaceId`, and every one of the 64 Dune & Dot clients carries a null `WorkspaceId`. So the two answers mean the opposite of what this doc first said:

- 64 clients listed, detail read 200: the workspace filter was **not** active, and the query passed every agency-wide row.
- 0 clients listed, detail read 404: the workspace filter **was** active, and it excluded every row whose `WorkspaceId` is null.

That is the defect: an active workspace hides agency-wide rows. It is not a lost scope.

The two query paths also disagree inside the same second, which matters for where to look:

| iteration | list | 0582a85f | fd9730a4 |
|---|---|---|---|
| 3 | 64 | 404 | 404 |
| 14 | 64 | 404 | 200 |
| 24 | 64 | 200 | 404 |
| 5, 10, 16 | 0 | 200 | 200 |
| 11 | 0 | 404 | 200 |

So there is not one workspace state per window: each request resolves it, and the list and the by-id read can disagree within a second. If the two endpoints resolve the current workspace through different code, that is where the difference will show.

Timing: in a 25-iteration run with the elapsed time recorded per call, no call took longer than 1.1 seconds and 7 iterations still flipped. So a stall is not required. In the earlier run the 19.3 second stall landed on a bad iteration (the list answered 0 on that iteration), which fits a query timing out and the scope resolving to null as a consequence, but it does not explain the flips that happen at normal latency.

Worker and build identity, a complete negative result: no `Set-Cookie` on any response (no affinity cookie of any name), no `Server` header, `X-Powered-By: ASP.NET` only, no version or build route (`/api/version`, `/api/health`, `/api/build`, `/api/system/info`, `/api/identity/version` all 404, and `/health` and `/version` serve the SPA), the SPA index identical across twelve fetches down to ETag `1dd8710e90a38d4` and Last-Modified `Tue, 08 Dec 2026 12:37:39 GMT`, and one peer address (46.4.165.209) for all fifty raw connections, including the three that 404'd. Nothing on the wire separates a failing request from a succeeding one, so two builds behind one address cannot be confirmed or ruled out from the client side.
