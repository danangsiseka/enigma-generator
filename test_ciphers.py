# Danang Siseka. 2026-12-19T06:56:04Z. Cipher Tests. Verify cipher round trips, validation, and character preservation. Python. Status: Complete

import unittest

from src.ciphers import caesar_cipher, fibonacci_cipher, transform_text, vigenere_cipher


# ===== CIPHER TESTS =====
# Begin — CIPHER TESTS
# Cover reversible behavior and invalid user input.
# Last Modified: 2026-12-19T06:56:04Z
class CipherTests(unittest.TestCase):
    def test_caesar_round_trip(self):
        original = "Hello, World! 123"
        encrypted = caesar_cipher(original, 3)
        self.assertEqual(encrypted, "Khoor, Zruog! 123")
        self.assertEqual(caesar_cipher(encrypted, 3, decrypt=True), original)

    def test_fibonacci_round_trip(self):
        original = "Fibonacci shift: Abc XYZ!"
        encrypted = fibonacci_cipher(original)
        self.assertNotEqual(encrypted, original)
        self.assertEqual(fibonacci_cipher(encrypted, decrypt=True), original)

    def test_vigenere_round_trip(self):
        original = "Attack at Dawn!"
        encrypted = vigenere_cipher(original, "LEMON")
        self.assertEqual(vigenere_cipher(encrypted, "lemon", decrypt=True), original)

    def test_non_letters_are_preserved(self):
        self.assertEqual(caesar_cipher("A-z 09!", 1), "B-a 09!")

    def test_caesar_key_validation(self):
        with self.assertRaises(ValueError):
            transform_text("hello", "caesar", "three")

    def test_vigenere_key_validation(self):
        with self.assertRaises(ValueError):
            transform_text("hello", "vigenere", "bad key!")

    def test_empty_text_is_rejected(self):
        with self.assertRaises(ValueError):
            transform_text("", "fibonacci")

    def test_unknown_method_is_rejected(self):
        with self.assertRaises(ValueError):
            transform_text("hello", "rot13")

# End — CIPHER TESTS

if __name__ == "__main__":
    unittest.main()
