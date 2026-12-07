# Known defects found by the simulation

Each entry names the exact request, what came back, and what correct behaviour
would look like. They are product defects on the test site, not harness bugs.

## 1. Inviting a person as Owner creates a Team Member with no workspace

Found 2026-12-07 while giving the owner a second login to inspect the simulated
data.

Request, sent as the seeded owner of Nile & Co.:

```
POST /api/tenant/agencies/ea2785bf-5707-4eb0-8739-c253748ae80d/invitations/team-member
{"email": "sim-viewer@sim.test", "role": "Owner"}
```

Response: `200 {"invitationId": "8219b6cc-8ae1-4662-99cf-21f0ee5e0f1c", "message": "Invitation sent successfully."}`

Accepting the invitation also returned 200 and the account was created in the
right tenant, so the invitation itself worked. What it produced did not match
the role that was asked for:

- `GET /api/identity/context` reports `role: ["TEAM_MEMBER"]` with 9 permissions,
  not an Owner with the 56 permissions the Owner role holds on that agency.
- The membership row points at the Team Member role (`AgencyRoleId` of the Team
  Member role, not Owner), and the account has no `WorkspaceMembers` rows at
  all, so it belongs to no workspace.
- Consequence: the account can log in but sees almost nothing. Its project list
  is empty apart from what is unscoped, and its leads list is empty.

Expected: the invitee gets the role that was requested, and a membership in the
agency's default workspace, so that an invitation accepted with role Owner
produces the same account the agency's own owner has. At minimum, an
unsupported role value should be rejected with a 400 rather than silently
downgraded.

Impact beyond this account: the simulation's invitation-accept leg could never
prove anything while this is true, because an accepted invitation always lands a
crippled Team Member, and any workflow that onboards a teammate with a role is
affected the same way.
