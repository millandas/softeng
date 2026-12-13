"""HIS - customer and restaurant order histories (SF-08, SF-09; IF-06, IF-07)."""
import unittest

import pricing
from tests.support import ApiTestCase, line, order_body


class HistoryTest(ApiTestCase):
    """Both journeys read the same recorded orders, newest first."""

    def test_his_01_newest_first_and_filtered_by_reader(self):
        """HIS-01: each reader sees only its orders, in reverse recording order (SF-08.4)."""
        self.order(order_body())
        self.order(order_body(line(102, 1), user_id=2))
        self.order(order_body(line(201, 1), restaurant_id=2))
        self.assertEqual([o["id"] for o in self.user_history(1)], [3, 1])
        self.assertEqual([o["id"] for o in self.restaurant_history(1)], [2, 1])
        self.assertEqual([o["id"] for o in self.restaurant_history(2)], [3])

    def test_his_02_empty_history_is_empty_list(self):
        """HIS-02: a user and a restaurant with no order both get [] (SF-08.5)."""
        self.assertEqual(self.user_history(3), [])
        self.assertEqual(self.restaurant_history(2), [])

    def test_his_03_recorded_order_survives_later_changes(self):
        """HIS-03 (Loop 2 TC5): ending a promotion and editing the menu change no history."""
        pricing.set_promotion(1, 101, 10)
        self.order(order_body())
        snapshot = self.user_history(1)
        pricing.remove_promotion(1, 101)
        self.update(101, {"price_cents": 9999, "available": False})
        self.assertEqual(self.user_history(1), snapshot)
        self.assertEqual(self.restaurant_history(1), snapshot)
        self.assertEqual(snapshot[0]["items"][0]["unit_price_cents"], 1125)


class HistoryRejectionTest(ApiTestCase):
    """Invalid or unknown readers get the contract's JSON errors."""

    def test_his_04_missing_user_rejected(self):
        """HIS-04: /orders without user_id gives 400."""
        self.assert_refused(self.client.get("/api/orders"), 400, "INVALID_REQUEST")

    def test_his_05_non_numeric_user_rejected(self):
        """HIS-05: user_id=abc gives 400."""
        self.assert_refused(self.client.get("/api/orders?user_id=abc"), 400, "INVALID_REQUEST")

    def test_his_06_unknown_user_rejected(self):
        """HIS-06: user 99 gives 404."""
        self.assert_refused(self.client.get("/api/orders?user_id=99"), 404, "NOT_FOUND")

    def test_his_07_zero_restaurant_rejected(self):
        """HIS-07: restaurant 0 is not an identifier: 400."""
        self.assert_refused(self.client.get("/api/restaurants/0/orders"), 400, "INVALID_REQUEST")

    def test_his_08_unknown_restaurant_rejected(self):
        """HIS-08: restaurant 99 gives 404."""
        self.assert_refused(self.client.get("/api/restaurants/99/orders"), 404, "NOT_FOUND")

    def test_his_09_zero_user_rejected(self):
        """HIS-09: user_id=0 is not an identifier: 400."""
        self.assert_refused(self.client.get("/api/orders?user_id=0"), 400, "INVALID_REQUEST")

    def test_his_10_negative_user_rejected(self):
        """HIS-10: user_id=-1 is not an identifier: 400."""
        self.assert_refused(self.client.get("/api/orders?user_id=-1"), 400, "INVALID_REQUEST")

    def test_his_11_boolean_user_rejected(self):
        """HIS-11: user_id=true is text, not an identifier: 400."""
        self.assert_refused(self.client.get("/api/orders?user_id=true"), 400, "INVALID_REQUEST")


if __name__ == "__main__":
    unittest.main()
