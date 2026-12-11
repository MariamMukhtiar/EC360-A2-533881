"""Unit tests for the registration workflow (QM-5)."""
import unittest

import auth_service


class TestRegistration(unittest.TestCase):
    def setUp(self):
        auth_service._users.clear()

    def test_successful_registration(self):
        result = auth_service.register_user("ali@nust.edu.pk", "StrongPass1")
        self.assertEqual(result["status"], "PENDING_VERIFICATION")

    def test_password_is_hashed_not_plain(self):
        auth_service.register_user("ali@nust.edu.pk", "StrongPass1")
        stored = auth_service._users["ali@nust.edu.pk"]["password"]
        self.assertNotIn("StrongPass1", stored)
        self.assertTrue(auth_service.verify_password("StrongPass1", stored))

    def test_duplicate_email_rejected(self):
        auth_service.register_user("ali@nust.edu.pk", "StrongPass1")
        with self.assertRaises(ValueError):
            auth_service.register_user("ali@nust.edu.pk", "OtherPass22")

    def test_weak_password_rejected(self):
        with self.assertRaises(ValueError):
            auth_service.register_user("ali@nust.edu.pk", "short")

    def test_invalid_email_rejected(self):
        with self.assertRaises(ValueError):
            auth_service.register_user("not-an-email", "StrongPass1")


if __name__ == "__main__":
    unittest.main()
