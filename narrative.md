## What happened

```
13:57:43  system signed in
13:57:43  system loaded their workspace context
13:57:44  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:57:45  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:57:46  Karim Nasser (Owner) listed the people in the workspace
13:57:47  Karim Nasser (Owner) opened the client list
13:57:47  system signed in
13:57:48  Staff Designer (Designer) read GET /api/projects
13:57:49  Staff Designer (Designer) wrote POST /api/timetracking/entries SIM episode time entry
13:57:49  Staff Designer (Designer) wrote PUT /api/timetracking/entries/{id} SIM episode time entry, edited
13:57:50  Staff Designer (Designer) read GET /api/timetracking/entries
13:57:51  system signed in
13:57:51  Staff ProjectManager (Project Manager) wrote POST /api/timetracking/entries/{id}/approve  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"timetracking.manage"}
13:57:52  Staff Designer (Designer) wrote DELETE /api/timetracking/entries/{id}
13:57:52  Staff Designer (Designer) read GET /api/timetracking/entries
13:57:53  Staff Designer (Designer) wrote POST /api/timetracking/timer/start
13:57:54  Staff Designer (Designer) read GET /api/timetracking/timer/active
13:57:54  Staff Designer (Designer) wrote POST /api/timetracking/timer/stop
13:57:55  system signed in
13:57:56  system loaded their workspace context
13:57:56  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:57:57  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:57:58  Owner Agency3 (Owner) listed the people in the workspace
13:57:59  Owner Agency3 (Owner) opened the client list
13:57:59  system signed in
13:58:00  Staff Designer (Designer) read GET /api/projects
13:58:00  Staff Designer (Designer) wrote POST /api/timetracking/entries SIM no project  -> FAILED 400 Bad Request {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"Project is required. Time must be logged against a project of a client.","message":"Project is required. Time must be logged against a pr
13:58:01  Staff Designer (Designer) wrote POST /api/timetracking/timer/start  -> FAILED 400 Bad Request {"type":"https://httpstatuses.io/400","title":"Bad Request","status":400,"detail":"Project is required. Time must be logged against a project of a client.","message":"Project is required. Time must be logged against a pr
```
