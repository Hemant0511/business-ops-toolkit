"""Regression tests for combining fictional insurance branch totals."""

import unittest

from insurance import calculate


class InsuranceAggregationTests(unittest.TestCase):
    def test_unequal_branch_sizes(self):
        rows = [
            dict(premium=80, target=100, renewed=9, due=10,
                 wins=2, opportunities=5),
            dict(premium=120, target=200, renewed=10, due=50,
                 wins=5, opportunities=10),
        ]
        result = calculate(rows)
        self.assertEqual(result["premium"], "200")
        self.assertEqual(result["target_attainment_pct"], 66.67)
        # Pool counts: 19 / 60 = 31.67%, not the mean of 90% and 20%.
        self.assertEqual(result["policy_renewal_pct"], 31.67)
        self.assertEqual(result["conversion_pct"], 46.67)


if __name__ == "__main__":
    unittest.main()
