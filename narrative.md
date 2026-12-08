## What happened

```
13:13:07  system signed in
13:13:08  system loaded their workspace context
13:13:09  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:13:09  Owner owner read GET /api/tenant/agencies/{id}/team-members
13:13:10  Karim Nasser (Owner) listed the people in the workspace
13:13:11  Karim Nasser (Owner) opened the client list
13:13:12  system signed in
13:13:12  Staff ProjectManager (Project Manager) read GET /api/projects
13:13:13  Staff ProjectManager (Project Manager) wrote POST /api/tasks SIM-task-6673
13:13:14  Staff ProjectManager (Project Manager) wrote POST /api/tasks/{id}/status
13:13:14  Staff ProjectManager (Project Manager) wrote POST /api/tasks/{id}/checklist SIM-checklist item
13:13:15  Staff ProjectManager (Project Manager) wrote POST /api/tasks/{id}/checklist/{id}/complete
13:13:16  Staff ProjectManager (Project Manager) wrote POST /api/tasks/{id}/comments
13:13:16  system signed in
13:13:17  Staff Designer (Designer) wrote POST /api/tasks SIM-designer-task  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow assigning tasks (needs the tasks.assign permission).","permission":"tasks.assign"}
13:13:18  system signed in
13:13:18  Client Portal (Client) read GET /api/tasks  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"tasks.view"}
```
