## What happened

```
12:57:13  system signed in
12:57:14  system loaded their workspace context
12:57:15  Owner owner read GET /api/tenant/agencies/{id}/team-members
12:57:15  Owner owner read GET /api/tenant/agencies/{id}/team-members
12:57:16  Karim Nasser (Owner) listed the people in the workspace
12:57:17  Karim Nasser (Owner) opened the client list
12:57:17  system signed in
12:57:18  Staff ProjectManager (Project Manager) read GET /api/resource/availability
12:57:19  Staff ProjectManager (Project Manager) wrote POST /api/resource/availability
12:57:19  Staff ProjectManager (Project Manager) read GET /api/resource/availability
12:57:20  Staff ProjectManager (Project Manager) wrote DELETE /api/resource/availability/{id}
12:57:20  Staff ProjectManager (Project Manager) read GET /api/resource/availability
12:57:21  Staff ProjectManager (Project Manager) read GET /api/resource/skills
12:57:21  Staff ProjectManager (Project Manager) wrote POST /api/resource/skills
12:57:22  Staff ProjectManager (Project Manager) read GET /api/resource/skills
12:57:23  Staff ProjectManager (Project Manager) wrote DELETE /api/resource/skills/{id}
12:57:23  Staff ProjectManager (Project Manager) read GET /api/resource-management/allocations
12:57:24  Karim Nasser (Owner) read GET /api/hr/employees
12:57:24  Karim Nasser (Owner) read GET /api/projects
12:57:25  Karim Nasser (Owner) read GET /api/resource-management/allocations
12:57:25  Karim Nasser (Owner) read GET /api/resource-management/team-capacity
12:57:26  system signed in
12:57:27  Staff Designer (Designer) read GET /api/resource/availability  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"resource.view"}
12:57:27  Staff Designer (Designer) read GET /api/resource/skills  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your role does not allow this action.","permission":"resource.view"}
```
