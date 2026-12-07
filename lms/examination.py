"""Exam submission: snapshot submitted answers before scoring."""
from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class Submission:
    student_id: str
    exam_id: str
    answers: dict[str, str]
    score: int


def submit_exam(student_id: str, exam_id: str, answers: Mapping[str, str],
                answer_key: Mapping[str, str]) -> Submission:
    """Return an immutable submission record with an independent answer snapshot.

    In-memory demonstration only; production would write this snapshot to a database.
    """
    if not student_id or not exam_id:
        raise ValueError("Student ID and exam ID are required")
    if not set(answers).issubset(answer_key):
        raise ValueError("Submission contains unknown question IDs")
    saved = dict(answers)
    score = sum(value == answer_key[qid] for qid, value in saved.items())
    return Submission(student_id, exam_id, saved, score)
