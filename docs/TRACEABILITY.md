# Case Study 4 — Requirement-to-code traceability

## Q10 · Automatic assignment reminders

| Stage | Link | State |
|---|---|---|
| Requirement | [Jira SCRUM-53](https://ca-portal-spm.atlassian.net/browse/SCRUM-53) | Story created; acceptance criteria recorded |
| Task scheduling | [Asana LMS task](https://app.asana.com/1/1220925082842479/project/1221225956570763/task/1221226597137055) | Task assigned with deadline |
| Development ticket | [GitHub #14](https://github.com/md-z-ishan/Online-Lerning-Management-System/issues/14) | Closed automatically by PR |
| Feature branch | `feature/assignment-reminders` | Code committed |
| Review and merge | [PR #16](https://github.com/md-z-ishan/Online-Lerning-Management-System/pull/16) | Reviewed, checks passed, merged |
| Implementation | [lms/reminders.py](../lms/reminders.py) | Reminder eligibility, skip submitted, deduplication |
| Automated checks | [tests/test_reminders.py](../tests/test_reminders.py) | 24h/1h and edge cases |

**Scope distinction:** No email/SMS is actually sent; the feature selects due reminder events. Scheduler, notification adapter, and durable sent keys are future production work.

## Q8 · Two developers, separate branches and PRs

- [PR #11](https://github.com/md-z-ishan/Online-Lerning-Management-System/pull/11) — `feature/examination-module` — reviewed and merged
- [PR #12](https://github.com/md-z-ishan/Online-Lerning-Management-System/pull/12) — `feature/assignment-module` — reviewed and merged

Both branches were authored through the connected account for this academic simulation; no separate developer identities were impersonated.

## Q9 · Examination answer retrieval defect

- [Bug #13](https://github.com/md-z-ishan/Online-Lerning-Management-System/issues/13) — automatically closed by [PR #15](https://github.com/md-z-ishan/Online-Lerning-Management-System/pull/15) using `Fixes #13`
- `lms/submission_store.py` adds **in-memory** defensive retrieval; not a durable database

## Q7 · Development tracking

- Ten development issues: [#1–#10](https://github.com/md-z-ishan/Online-Lerning-Management-System/issues)
- Planned milestone names: M1 Foundation, M2 Assessments, M3 Quality & Integration. They are **not created on GitHub yet** because milestone creation is unavailable through the current connector.
- Default labels (`bug`, `enhancement`, `documentation`) are applied. Custom label creation remains pending.
