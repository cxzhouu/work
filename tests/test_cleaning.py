import unittest

from app.utils.cleaning import normalize_salary


class CleaningTestCase(unittest.TestCase):
    def test_normalize_salary_range(self):
        min_salary, max_salary = normalize_salary("10k-15k")
        self.assertEqual(min_salary, 10000)
        self.assertEqual(max_salary, 15000)

    def test_normalize_salary_single(self):
        min_salary, max_salary = normalize_salary("12k")
        self.assertEqual(min_salary, 12000)
        self.assertEqual(max_salary, 12000)


if __name__ == "__main__":
    unittest.main()
