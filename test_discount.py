import unittest

from discount import calculate_discount


class TestCalculateDiscount(unittest.TestCase):
    def test_no_discount_below_threshold(self):
        self.assertEqual(calculate_discount(500, True), 500)

    def test_student_discount_at_threshold(self):
        self.assertEqual(calculate_discount(1000, True), 900)

    def test_no_discount_for_non_student(self):
        self.assertEqual(calculate_discount(1000, False), 1000)

    def test_negative_total_raises_value_error(self):
        with self.assertRaises(ValueError):
            calculate_discount(-1, True)

    def test_negative_total_non_student_raises_value_error(self):
        with self.assertRaises(ValueError):
            calculate_discount(-100, False)


if __name__ == "__main__":
    unittest.main()
