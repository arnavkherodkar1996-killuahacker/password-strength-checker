import unittest

from checker import check_strength, generate_password, rating


class CheckerTests(unittest.TestCase):
    def test_weak_password(self):
        score, tips = check_strength("sunflower")
        self.assertEqual(score, 2)
        self.assertIn("Add a number.", tips)

    def test_strong_password(self):
        self.assertEqual(check_strength("Sunflower-Rocket7"), (7, []))

    def test_leaked_password_is_very_weak(self):
        self.assertTrue(rating(7, 5).startswith("Very weak"))

    def test_generator(self):
        password = generate_password()
        self.assertEqual(len(password), 16)
        self.assertEqual(check_strength(password)[1], [])


if __name__ == "__main__":
    unittest.main()
