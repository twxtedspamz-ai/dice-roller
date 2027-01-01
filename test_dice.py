import unittest

from dice import roll


class RollTest(unittest.TestCase):
    def test_rolls_stay_in_range(self):
        rolls, total = roll("200d6")
        self.assertEqual(len(rolls), 200)
        self.assertTrue(all(1 <= value <= 6 for value in rolls))
        self.assertEqual(total, sum(rolls))

    def test_count_is_optional_and_bonus_is_added(self):
        self.assertEqual(roll("d1"), ([1], 1))
        self.assertEqual(roll("3d1+4"), ([1, 1, 1], 7))
        self.assertEqual(roll("2D1-5"), ([1, 1], -3))

    def test_bad_specs_are_rejected(self):
        for spec in ("", "6", "0d6", "2d0", "2d6+", "2d6 + 1"):
            with self.assertRaises(ValueError):
                roll(spec)


if __name__ == "__main__":
    unittest.main()
