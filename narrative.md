## What happened

```
13:15:49  system signed in
13:15:50  system loaded their workspace context
13:15:50  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:15:51  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:15:52  Karim Nasser (Owner) listed the people in the workspace
13:15:53  Karim Nasser (Owner) opened the client list
13:15:53  system signed in
13:15:54  Staff Designer (Designer) read GET /api/projects
13:15:55  Staff Designer (Designer) wrote POST /api/timetracking/entries SIM episode time entry
13:15:56  Staff Designer (Designer) wrote PUT /api/timetracking/entries/{id} SIM episode time entry, edited
13:15:56  Staff Designer (Designer) read GET /api/timetracking/entries
13:15:57  system signed in
13:15:58  Staff ProjectManager (Project Manager) wrote POST /api/timetracking/entries/{id}/approve  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"timetracking.manage"}
13:15:58  Staff Designer (Designer) wrote DELETE /api/timetracking/entries/{id}
13:15:59  Staff Designer (Designer) read GET /api/timetracking/entries
13:15:59  Staff Designer (Designer) wrote POST /api/timetracking/timer/start
13:16:00  Staff Designer (Designer) read GET /api/timetracking/timer/active
13:16:01  Staff Designer (Designer) wrote POST /api/timetracking/timer/stop
```
