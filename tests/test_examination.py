import unittest
from lms.examination import submit_exam


class ExaminationTests(unittest.TestCase):
    def test_answers_survive_client_clear(self):
        client = {"q1": "A", "q2": "C"}
        record = submit_exam("student-1", "exam-1", client, {"q1": "A", "q2": "B"})
        client.clear()
        self.assertEqual(record.answers, {"q1": "A", "q2": "C"})
        self.assertEqual(record.score, 1)

    def test_unknown_question_rejected(self):
        with self.assertRaises(ValueError):
            submit_exam("s", "e", {"unknown": "A"}, {"q1": "A"})


if __name__ == "__main__":
    unittest.main()
