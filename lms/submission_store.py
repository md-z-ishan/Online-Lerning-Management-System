"""In-memory exam submission store for a focused academic bug-fix demo.

WARNING: records disappear on process restart; use a real database in production.
"""
from dataclasses import dataclass, field
from lms.examination import Submission, submit_exam
from typing import Mapping


@dataclass
class ExamSubmissionStore:
    _submissions: dict[tuple[str, str], Submission] = field(default_factory=dict)

    def save(self, student_id: str, exam_id: str, answers: Mapping[str, str],
             answer_key: Mapping[str, str]) -> Submission:
        saved = submit_exam(student_id, exam_id, answers, answer_key)
        self._submissions[(student_id, exam_id)] = saved
        return self.get(student_id, exam_id)

    def get(self, student_id: str, exam_id: str) -> Submission:
        """Return a defensive copy so callers cannot mutate stored answers."""
        item = self._submissions[(student_id, exam_id)]
        return Submission(item.student_id, item.exam_id, dict(item.answers), item.score)
