"""PRC - unit tests for PricingService: promotion and rounding (Cycle 2 rule).

Rule: unit price = menu price x (100 - percent off) / 100, rounded to the cent
per portion, halves rounded up. No HTTP and no stored orders involved.
"""
import unittest

import pricing


class PricingTest(unittest.TestCase):
    """Price of one portion of a dish."""

    def setUp(self):
        pricing.clear_promotions()
        self.addCleanup(pricing.clear_promotions)

    def price(self, price_cents, restaurant_id=1, dish_id=101):
        """Charged unit price for a dish with this menu price."""
        return pricing.unit_price_cents(restaurant_id, {"id": dish_id, "price_cents": price_cents})

    def test_prc_01_exact_half_cent_rounds_up(self):
        """PRC-01 (Loop 2 TC4): 10% off 1245 is 1120.5, charged 1121.

        The lower neighbour 1120 is even, so banker's rounding (half to even) would
        charge 1120: this case tells the two rules apart.
        """
        pricing.set_promotion(1, 101, 10)
        self.assertEqual(self.price(1245), 1121)

    def test_prc_02_below_half_cent_rounds_down(self):
        """PRC-02: 10% off 1006 is 905.4, charged 905."""
        pricing.set_promotion(1, 101, 10)
        self.assertEqual(self.price(1006), 905)

    def test_prc_03_above_half_cent_rounds_up(self):
        """PRC-03: 12.5% off 1002 is 876.75, charged 877."""
        pricing.set_promotion(1, 101, "12.5")
        self.assertEqual(self.price(1002), 877)

    def test_prc_04_no_promotion_charges_menu_price(self):
        """PRC-04: without a promotion the menu price is charged (baseline, SF-10.1)."""
        self.assertEqual(self.price(1250), 1250)

    def test_prc_05_promotion_scoped_to_restaurant_and_dish(self):
        """PRC-05: a promotion on dish 101 of restaurant 1 affects no other dish (SF-02.3)."""
        pricing.set_promotion(1, 101, 50)
        self.assertEqual(self.price(1000, restaurant_id=2, dish_id=101), 1000)
        self.assertEqual(self.price(1000, restaurant_id=1, dish_id=102), 1000)

    def test_prc_06_full_discount_accepted(self):
        """PRC-06: 100% off is the last accepted percentage; the dish costs 0."""
        pricing.set_promotion(1, 101, 100)
        self.assertEqual(self.price(1250), 0)

    def test_prc_07_over_full_discount_rejected(self):
        """PRC-07: 101% off is the first rejected percentage; no promotion is stored."""
        with self.assertRaises(ValueError):
            pricing.set_promotion(1, 101, 101)
        self.assertEqual(self.price(1250), 1250)

    def test_prc_08_zero_discount_accepted(self):
        """PRC-08: 0% off is the lowest accepted percentage; the menu price is charged."""
        pricing.set_promotion(1, 101, 0)
        self.assertEqual(self.price(1250), 1250)

    def test_prc_09_negative_discount_rejected(self):
        """PRC-09: -1% (a surcharge) is rejected; no promotion is stored."""
        with self.assertRaises(ValueError):
            pricing.set_promotion(1, 101, -1)
        self.assertEqual(self.price(1250), 1250)


if __name__ == "__main__":
    unittest.main()
