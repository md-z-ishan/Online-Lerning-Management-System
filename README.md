# Online Learning Management System — Agile Practical

**Case Study 4 (Q7–Q10)** · GitHub, Jira and Asana collaboration exercise.

This is a **Python reference implementation**, not a deployed website or complete production LMS. It demonstrates examination answer snapshotting, assignment upload validation, and deadline-reminder eligibility. It does not provide a database, authentication, file storage, email delivery, or scheduler.

## Modules and workflow
- **Course registration:** GitHub issues track design and enrollment validation requirements.
- **Examination:** `lms/examination.py` snapshots submitted answers and grades against an answer key; tests protect against clearing the caller's dictionary.
- **Assignments:** `lms/assignments.py` validates submission extensions and creates a receipt object.
- **Reminders:** `lms/reminders.py` selects 24-hour and 1-hour reminder events, skips submitted work and suppresses keys already delivered by a caller.
- **Tests:** `python3 -m unittest discover -s tests -v`.

## Practical tracking
**Q7:** ten GitHub development issues; planned milestones `M1 Foundation`, `M2 Assessments`, `M3 Quality & Integration`. Labels use built-in GitHub labels unless custom labels are configured separately. See Issues tab for progress.

**Q8:** separate `feature/examination-module` and `feature/assignment-module` branches; open PRs, review changes, then merge.

**Q9:** file a simulated examination-answer-loss defect and reference it with `Fixes #<issue>` in the fix PR.

**Q10 traceability:** [Jira SCRUM-53](https://ca-portal-spm.atlassian.net/browse/SCRUM-53) → [Asana reminder task](https://app.asana.com/1/1220925082842479/project/1221225956570763/task/1221226597137055) → GitHub reminder issue and PR.

## Run unit tests
```bash
python3 -m unittest discover -s tests -v
```

## Limitations
This exercise uses academic scenarios. A passing in-memory test does not demonstrate production persistence or actual message delivery. Do not deploy as a real LMS without security, persistence, error handling and end-to-end testing.
