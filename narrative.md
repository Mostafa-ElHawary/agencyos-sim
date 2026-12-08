## What happened

```
12:34:47  system signed in
12:34:48  system loaded their workspace context
12:34:49  Owner owner read GET /api/tenant/agencies/{id}/team-members
12:34:49  Owner owner read GET /api/tenant/agencies/{id}/team-members
12:34:50  Karim Nasser (Owner) listed the people in the workspace
12:34:51  Karim Nasser (Owner) opened the client list
12:34:52  Karim Nasser (Owner) read GET /api/platform-security/health  -> FAILED 403 FORBIDDEN {"error":"FORBIDDEN","message":"Your platform role does not allow this action.","permission":"platform.security.view"}
12:34:52  system signed in
12:34:53  SystemAdmin system-admin read GET /api/platform-security/health
12:34:54  SystemAdmin system-admin read GET /api/platform-security/incidents
12:34:55  SystemAdmin system-admin read GET /api/platform-security/compliance/overview
12:34:55  SystemAdmin system-admin read GET /api/platform-security/governance/summary  -> FAILED 503  <html><body>Maintenance in progress</body></html>
12:34:56  SystemAdmin system-admin read GET /api/platform-security/settings/geo-status  -> FAILED 503  <html><body>Maintenance in progress</body></html>
12:34:56  SystemAdmin system-admin read GET /api/platform-security/settings  -> FAILED 503  <html><body>Maintenance in progress</body></html>
12:34:57  SystemAdmin system-admin read GET /api/platform-security/settings/history  -> FAILED 503  <html><body>Maintenance in progress</body></html>
12:34:57  Karim Nasser (Owner) read GET /api/projects  -> FAILED 503  <html><body>Maintenance in progress</body></html>
```
