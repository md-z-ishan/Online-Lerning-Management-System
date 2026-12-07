import unittest
from lms.assignments import submit_assignment


class AssignmentTests(unittest.TestCase):
    def test_pdf_submission_receipt(self):
        result = submit_assignment("student-1", "assignment-1", "work.pdf")
        self.assertEqual(result.filename, "work.pdf")

    def test_reject_unsupported_extension(self):
        with self.assertRaises(ValueError):
            submit_assignment("s", "a", "script.exe")


if __name__ == "__main__":
    unittest.main()
