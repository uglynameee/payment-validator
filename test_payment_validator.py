import unittest
from payment_validator import check_bik, check_account, normalize_amount, normalize_purpose

class TestPaymentValidator(unittest.TestCase):
    def test_bik_valid(self):
        self.assertTrue(check_bik("012345678"))
    def test_bik_invalid(self):
        self.assertFalse(check_bik("12345678"))
    def test_account(self):
        self.assertTrue(check_account("12345678901234567890"))
        self.assertFalse(check_account("1234567890123456789A"))
    def test_amount(self):
        self.assertEqual(normalize_amount(" 1250,50 "), "1250.50")
    def test_invalid_amount(self):
        for value in ("0", "-10", "12.345", "abc"):
            self.assertIsNone(normalize_amount(value))
    def test_purpose(self):
        self.assertEqual(normalize_purpose(" Оплата   услуг "), "Оплата услуг")
        self.assertIsNone(normalize_purpose("   "))
        self.assertIsNone(normalize_purpose("а" * 141))

if __name__ == "__main__":
    unittest.main()
