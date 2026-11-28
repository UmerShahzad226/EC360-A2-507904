import unittest
from auth_service import USERS_DB, hash_password, register_user

class TestAuthService(unittest.TestCase):
    def setUp(self):
        USERS_DB.clear()

    def test_register_user_success(self):
        result = register_user("umer@example.com", "StrongPass123")
        self.assertEqual(result["status"], "registered_pending_verification")
        self.assertIn("umer@example.com", USERS_DB)

    def test_password_hash_is_salted(self):
        h1 = hash_password("StrongPass123")
        h2 = hash_password("StrongPass123")
        self.assertNotEqual(h1, h2)

if __name__ == "__main__":
    unittest.main()
