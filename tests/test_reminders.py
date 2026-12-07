import unittest
from datetime import datetime, timedelta, timezone
from lms.reminders import Assignment, reminders_due


class ReminderTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 12, 8, 12, tzinfo=timezone.utc)

    def test_24h_reminder(self):
        a = Assignment("a1", "s1", self.now + timedelta(hours=24))
        self.assertEqual(reminders_due([a], self.now, set())[0].hours_before, 24)

    def test_1h_reminder(self):
        a = Assignment("a1", "s1", self.now + timedelta(hours=1))
        self.assertEqual(reminders_due([a], self.now, set())[0].hours_before, 1)

    def test_skip_submitted_and_already_sent(self):
        a = Assignment("a1", "s1", self.now + timedelta(hours=24))
        self.assertEqual(reminders_due([a], self.now, {("a1", "s1", 24)}), [])
        self.assertEqual(reminders_due([Assignment("a1", "s1", a.due_at, True)], self.now, set()), [])

    def test_reject_naive_timestamp(self):
        a = Assignment("a1", "s1", self.now + timedelta(hours=24))
        with self.assertRaises(ValueError):
            reminders_due([a], datetime(2026, 12, 8, 12), set())


if __name__ == "__main__":
    unittest.main()
