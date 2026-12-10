import unittest
from auth_service import register_user, users

class TestRegistration(unittest.TestCase):

    def setUp(self):
        users.clear()

    def test_successful_registration(self):
        result = register_user("tahir", "tahir@example.com", "password123")
        self.assertTrue(result["success"])
        self.assertIn("tahir", users)

    def test_password_is_hashed(self):
        register_user("tahir", "tahir@example.com", "password123")
        self.assertNotEqual(users["tahir"]["password"], "password123")

    def test_duplicate_username(self):
        register_user("tahir", "tahir@example.com", "password123")
        result = register_user("tahir", "another@example.com", "password456")
        self.assertFalse(result["success"])

if __name__ == "__main__":
    unittest.main()
