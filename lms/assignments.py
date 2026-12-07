"""Validate assignment submissions and return a receipt (in-memory demo)."""
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class AssignmentSubmission:
    student_id: str
    assignment_id: str
    filename: str
    submitted_at: datetime


def submit_assignment(student_id: str, assignment_id: str, filename: str,
                      *, now: datetime | None = None) -> AssignmentSubmission:
    if not student_id or not assignment_id:
        raise ValueError("Student and assignment identifiers are required")
    if not filename.lower().endswith((".pdf", ".docx")):
        raise ValueError("Only PDF or DOCX submissions are supported")
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        raise ValueError("Submission timestamp must be timezone aware")
    return AssignmentSubmission(student_id, assignment_id, filename, now)
