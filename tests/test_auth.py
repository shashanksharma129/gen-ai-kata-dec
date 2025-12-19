import unittest
import os
import yaml
from src.auth import load_users, authenticate, get_allowed_views


class TestAuth(unittest.TestCase):

    def setUp(self):
        self.config_path = "config/test_users.yaml"
        self.test_users = {
            "users": [
                {
                    "username": "test_user",
                    "name": "Test User",
                    "password": "password",
                    "role": "Reporting Analyst",
                },
                {
                    "username": "admin_user",
                    "name": "Admin User",
                    "password": "admin",
                    "role": "CXO",
                },
            ]
        }
        with open(self.config_path, "w") as f:
            yaml.dump(self.test_users, f)

    def tearDown(self):
        if os.path.exists(self.config_path):
            os.remove(self.config_path)

    def test_load_users(self):
        users = load_users(self.config_path)
        self.assertEqual(len(users), 2)
        self.assertEqual(users[0]["username"], "test_user")

    def test_authenticate_success(self):
        users = self.test_users["users"]
        user = authenticate("test_user", "password", users)
        self.assertIsNotNone(user)
        self.assertEqual(user["role"], "Reporting Analyst")

    def test_authenticate_failure(self):
        users = self.test_users["users"]
        user = authenticate("test_user", "wrong_password", users)
        self.assertIsNone(user)

    def test_get_allowed_views_cxo(self):
        views = get_allowed_views("CXO")
        self.assertIn("Executive Summary", views)

    def test_get_allowed_views_analyst(self):
        views = get_allowed_views("Reporting Analyst")
        self.assertNotIn("Executive Summary", views)


if __name__ == "__main__":
    unittest.main()
