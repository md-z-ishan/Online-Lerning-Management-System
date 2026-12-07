"""Select assignment reminders; a separate system must deliver and persist them."""
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Iterable


@dataclass(frozen=True)
class Assignment:
    id: str
    student_id: str
    due_at: datetime
    submitted: bool = False


@dataclass(frozen=True)
class Reminder:
    assignment_id: str
    student_id: str
    hours_before: int


def reminders_due(assignments: Iterable[Assignment], now: datetime,
                  sent_keys: set[tuple[str, str, int]],
                  *, window: timedelta = timedelta(minutes=5)) -> list[Reminder]:
    """Select 24h/1h reminders in [now, now+window), skipping sent keys.

    Does not send messages or mutate sent_keys. The application must persist
    sent keys *after* delivery, and use a durable queue to retry failed sends.
    """
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    if window <= timedelta(0):
        raise ValueError("window must be positive")
    now_utc = now.astimezone(timezone.utc)
    due: list[Reminder] = []
    for assignment in assignments:
        if assignment.submitted:
            continue
        if assignment.due_at.tzinfo is None:
            raise ValueError("assignment due_at must be timezone-aware")
        deadline = assignment.due_at.astimezone(timezone.utc)
        for hours in (24, 1):
            trigger = deadline - timedelta(hours=hours)
            key = (assignment.id, assignment.student_id, hours)
            if now_utc <= trigger < now_utc + window and key not in sent_keys:
                due.append(Reminder(*key))
    return due
