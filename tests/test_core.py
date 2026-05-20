import unittest

from holehe.core import is_email, normalize_email_input


class CoreEmailInputTests(unittest.TestCase):
    def test_normalize_email_input_keeps_regular_email(self):
        email = "aureoles89@gmail.com"
        self.assertEqual(normalize_email_input(email), email)
        self.assertTrue(is_email(normalize_email_input(email)))

    def test_normalize_email_input_extracts_email_after_slash(self):
        normalized = normalize_email_input("holehe/aureoles89@gmail.com")
        self.assertEqual(normalized, "aureoles89@gmail.com")
        self.assertTrue(is_email(normalized))

    def test_normalize_email_input_does_not_change_invalid_text(self):
        normalized = normalize_email_input("holehe/not-an-email")
        self.assertEqual(normalized, "holehe/not-an-email")
        self.assertFalse(is_email(normalized))


if __name__ == "__main__":
    unittest.main()
