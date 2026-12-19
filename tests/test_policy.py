import unittest
from password_strength_checker import check_pass

class PolicyTests(unittest.TestCase):
    def test_passphrase(self):
        self.assertEqual(check_pass('river lantern meadow orbit'), [])
    def test_short(self):
        self.assertTrue(check_pass('short'))
    def test_common(self):
        self.assertIn('Your password is a commonly used password', check_pass('Password12345678'))
    def test_identity(self):
        self.assertTrue(check_pass('Example@example.com', 'example@example.com', ''))
    def test_repeat(self):
        self.assertTrue(check_pass('a'*20))
    def test_unicode(self):
        self.assertEqual(check_pass('नदी और पहाड़ सुंदर हैं'), [])
    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            check_pass(None)
    def test_invalid_length(self):
        with self.assertRaises(ValueError):
            check_pass('abc', min_length=0)
    def test_custom_length(self):
        self.assertEqual(check_pass('long phrase', min_length=8), [])
