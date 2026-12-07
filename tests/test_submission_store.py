import unittest
from lms.submission_store import ExamSubmissionStore


class ExamAnswerRetrievalRegressionTests(unittest.TestCase):
    def test_retrieval_survives_client_data_clear(self):
        store = ExamSubmissionStore()
        client = {"q1": "B", "q2": "A"}
        store.save("student-1", "exam-5", client, {"q1": "B", "q2": "C"})
        client.clear()
        restored = store.get("student-1", "exam-5")
        self.assertEqual(restored.answers, {"q1": "B", "q2": "A"})
        self.assertEqual(restored.score, 1)

    def test_mutating_returned_record_does_not_change_store(self):
        store = ExamSubmissionStore()
        record = store.save("s", "e", {"q1": "A"}, {"q1": "A"})
        record.answers.clear()
        self.assertEqual(store.get("s", "e").answers, {"q1": "A"})


if __name__ == "__main__":
    unittest.main()
