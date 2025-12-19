import unittest
import os
from src.logger import log_action, get_logs, LOG_FILE


class TestLogger(unittest.TestCase):

    def setUp(self):
        # Ensure we start with a fresh log file for testing
        if os.path.exists(LOG_FILE):
            os.remove(LOG_FILE)

    def tearDown(self):
        if os.path.exists(LOG_FILE):
            os.remove(LOG_FILE)

    def test_log_action(self):
        log_action("test_user", "Test Action", "Details here")
        logs = get_logs()
        self.assertEqual(len(logs), 1)
        self.assertIn("test_user", logs[0])
        self.assertIn("Test Action", logs[0])
        self.assertIn("Details here", logs[0])

    def test_multiple_logs(self):
        log_action("user1", "Action 1")
        log_action("user2", "Action 2")
        logs = get_logs()
        self.assertEqual(len(logs), 2)
        self.assertIn("user1", logs[0])
        self.assertIn("user2", logs[1])


if __name__ == "__main__":
    unittest.main()
