# Permission matrix

Every permitted matter read requires current membership and explicit assignment. Organization discovery returns only current memberships. Organization administration has no implicit access.

| Operation | Platform admin | Org admin | Advocate | Associate | Reviewer | Read-only |
|---|---|---|---|---|---|---|
| Create matter | Denied | Denied | Own organization | Denied | Denied | Denied |
| Read matter | No operator grant | Assigned | Assigned | Assigned | Assigned | Assigned |
| Update, delete, archive | Deferred | Deferred | Deferred | Deferred | Deferred | Deferred |
| Upload, download, analyze | Deferred | Deferred | Deferred | Deferred | Deferred | Deferred |
| Review, approve, export | Deferred | Deferred | Deferred | Deferred | Deferred | Deferred |
| Invite, manage | Deferred | Deferred | Deferred | Deferred | Deferred | Deferred |

Plan tenant invitations and membership administration for org admins with safeguards against self-promotion. Associates may draft within assignment, and advocates and explicitly designated reviewers may review. Final report approval and export require separate confirmed permissions. Exceptional platform support access requires scoped, expiring approval and audit. Roles currently have no public mutation endpoints.
