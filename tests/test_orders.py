"""ORD - order submission: acceptance, pricing and rejection (SF-05, SF-06, SF-07; IF-05)."""
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

import pricing
from tests.support import FIXED_CREATED_AT, ApiTestCase, line, order_body, stored_state

# Number.MAX_SAFE_INTEGER: the largest integer a browser's JSON number holds exactly.
MAX_EXACT_CENTS = 9007199254740991


class OrderAcceptanceTest(ApiTestCase):
    """Accepted orders are priced on the server and recorded once, in both histories."""

    def test_ord_01_normal_order_same_in_both_histories(self):
        """ORD-01 (Loop 2 TC1): one snapshot with names, prices, total and UTC time."""
        response = self.order(order_body())
        self.assertEqual(response.status_code, 201)
        [mine], [theirs] = self.user_history(1), self.restaurant_history(1)
        self.assertEqual(mine, theirs)
        self.assertEqual(mine, {
            "id": response.get_json()["order_id"], "user_id": 1, "restaurant_id": 1,
            "created_at": FIXED_CREATED_AT,
            "items": [
                {"dish_id": 101, "name": "Vegetable bowl", "quantity": 2, "unit_price_cents": 1250},
                {"dish_id": 102, "name": "Soup", "quantity": 1, "unit_price_cents": 650}],
            "total_cents": 3150})

    def test_ord_02_promotion_charged_in_both_histories(self):
        """ORD-02 (Loop 2 TC2): 10% off dish 101 gives 1125 per bowl, total 2900, in both."""
        pricing.set_promotion(1, 101, 10)
        self.assertEqual(self.order(order_body()).status_code, 201)
        [mine], [theirs] = self.user_history(1), self.restaurant_history(1)
        self.assertEqual(mine, theirs)
        self.assertEqual([line["unit_price_cents"] for line in mine["items"]], [1125, 650])
        self.assertEqual(mine["total_cents"], 2900)

    def test_ord_03_current_price_applies_after_menu_loaded(self):
        """ORD-03: a price change after the menu was loaded applies (SF-06.1)."""
        self.menu(1)
        self.update(101, {"price_cents": 1300, "available": True})
        self.order(order_body())
        self.assertEqual(self.user_history(1)[0]["total_cents"], 2 * 1300 + 650)

    def test_ord_04_client_total_ignored(self):
        """ORD-04: a total sent by the client does not set the price (SF-06.2)."""
        self.order({**order_body(), "total_cents": 1})
        self.assertEqual(self.user_history(1)[0]["total_cents"], 3150)

    def test_ord_05_quantity_1_accepted(self):
        """ORD-05: quantity 1 is the lowest accepted quantity."""
        self.assertEqual(self.order(order_body(line(101, 1))).status_code, 201)
        self.assertEqual(self.user_history(1)[0]["items"][0]["quantity"], 1)

    def test_ord_06_quantity_99_accepted(self):
        """ORD-06: quantity 99 is the highest accepted quantity."""
        self.assertEqual(self.order(order_body(line(101, 99))).status_code, 201)
        self.assertEqual(self.user_history(1)[0]["total_cents"], 99 * 1250)

    def test_ord_07_created_at_recorded_in_utc(self):
        """ORD-07: a server clock at 14:00+02:00 is recorded as 12:00:00Z (SF-06.7)."""
        paris = datetime(2026, 10, 7, 14, 0, tzinfo=timezone(timedelta(hours=2)))
        with mock.patch("orders.clock", return_value=paris):
            self.order(order_body())
        self.assertEqual(self.user_history(1)[0]["created_at"], FIXED_CREATED_AT)


class OrderRequestRejectionTest(ApiTestCase):
    """Malformed requests: 400 or 415, nothing recorded, nothing changed (SF-05, SF-07)."""

    def setUp(self):
        super().setUp()
        self.record_earlier_order()

    def test_ord_08_quantity_0_rejected(self):
        """ORD-08: quantity 0 is the first rejected quantity below the range."""
        response = self.order(order_body(line(101, 0)))
        self.assert_refused_unchanged(response, 400, "INVALID_REQUEST")
        self.assertIn("101", response.get_json()["error"]["message"])

    def test_ord_09_quantity_100_rejected(self):
        """ORD-09: quantity 100 is the first rejected quantity above the range."""
        self.assert_refused_unchanged(self.order(order_body(line(101, 100))),
                                      400, "INVALID_REQUEST")

    def test_ord_10_boolean_quantity_rejected(self):
        """ORD-10: quantity true is not an integer (SF-05.2)."""
        self.assert_refused_unchanged(self.order(order_body(line(101, True))),
                                      400, "INVALID_REQUEST")

    def test_ord_11_non_integer_quantity_rejected(self):
        """ORD-11: quantity 1.0 is not an integer."""
        self.assert_refused_unchanged(self.order(order_body(line(101, 1.0))),
                                      400, "INVALID_REQUEST")

    def test_ord_12_empty_order_rejected(self):
        """ORD-12: an order with no line (SF-05.1)."""
        self.assert_refused_unchanged(self.order({**order_body(), "items": []}),
                                      400, "INVALID_REQUEST")

    def test_ord_13_duplicate_lines_rejected(self):
        """ORD-13: dish 101 in two lines (SF-05.3)."""
        response = self.order(order_body(line(101, 1), line(101, 2)))
        self.assert_refused_unchanged(response, 400, "INVALID_REQUEST")
        self.assertIn("101", response.get_json()["error"]["message"])

    def test_ord_14_boolean_user_rejected(self):
        """ORD-14: user_id true is not an identifier (SF-05.8)."""
        self.assert_refused_unchanged(self.order({**order_body(), "user_id": True}),
                                      400, "INVALID_REQUEST")

    def test_ord_15_negative_restaurant_rejected(self):
        """ORD-15: restaurant_id -1 is not an identifier (SF-05.8)."""
        self.assert_refused_unchanged(self.order({**order_body(), "restaurant_id": -1}),
                                      400, "INVALID_REQUEST")

    def test_ord_16_string_dish_rejected(self):
        """ORD-16: dish_id "101" is a string, not an integer (SF-05.9)."""
        self.assert_refused_unchanged(self.order(order_body(line("101", 1))),
                                      400, "INVALID_REQUEST")

    def test_ord_17_missing_items_rejected(self):
        """ORD-17: no items field (SF-05.9)."""
        self.assert_refused_unchanged(self.order({"user_id": 1, "restaurant_id": 1}),
                                      400, "INVALID_REQUEST")

    def test_ord_18_items_not_a_list_rejected(self):
        """ORD-18: items is an object, not a list (SF-05.9)."""
        self.assert_refused_unchanged(self.order({**order_body(), "items": line(101, 1)}),
                                      400, "INVALID_REQUEST")

    def test_ord_19_body_not_an_object_rejected(self):
        """ORD-19: the body is a JSON array, not an object."""
        self.assert_refused_unchanged(self.order([order_body()]), 400, "INVALID_REQUEST")

    def test_ord_20_non_json_body_rejected(self):
        """ORD-20: a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE."""
        self.assert_refused_unchanged(self.post_text("/api/orders"),
                                      415, "UNSUPPORTED_MEDIA_TYPE")

    def test_ord_21_invalid_json_rejected(self):
        """ORD-21: an unparsable JSON body gives 400 INVALID_REQUEST."""
        response = self.client.post("/api/orders", data="{bad", content_type="application/json")
        self.assert_refused_unchanged(response, 400, "INVALID_REQUEST")

    def test_ord_28_line_not_an_object_rejected(self):
        """ORD-28: a line that is a number, not an object (SF-05.9)."""
        self.assert_refused_unchanged(self.order({**order_body(), "items": [5]}),
                                      400, "INVALID_REQUEST")

    def test_ord_29_line_without_quantity_rejected(self):
        """ORD-29: a line with no quantity field (SF-05.9)."""
        self.assert_refused_unchanged(self.order({**order_body(), "items": [{"dish_id": 101}]}),
                                      400, "INVALID_REQUEST")

    def test_ord_30_null_body_rejected(self):
        """ORD-30: a JSON null body is valid JSON but not an order object."""
        response = self.client.post("/api/orders", data="null", content_type="application/json")
        self.assert_refused_unchanged(response, 400, "INVALID_REQUEST")
        self.assertIn("object", response.get_json()["error"]["message"])

    def test_ord_31_malformed_line_checked_before_references(self):
        """ORD-31: unknown user plus quantity 0 gives 400: form is checked before references."""
        response = self.order(order_body(line(101, 0), user_id=99))
        self.assert_refused_unchanged(response, 400, "INVALID_REQUEST")


class OrderReferenceRejectionTest(ApiTestCase):
    """Well-formed orders refused by the current data, or failing to store (SF-05, SF-07)."""

    def setUp(self):
        super().setUp()
        self.record_earlier_order()

    def test_ord_22_unknown_user_rejected(self):
        """ORD-22: user 99 does not exist (SF-05.5)."""
        self.assert_refused_unchanged(self.order(order_body(user_id=99)), 404, "NOT_FOUND")

    def test_ord_23_unknown_restaurant_rejected(self):
        """ORD-23: restaurant 99 does not exist (SF-05.6)."""
        self.assert_refused_unchanged(self.order(order_body(restaurant_id=99)), 404, "NOT_FOUND")

    def test_ord_24_unknown_dish_rejected(self):
        """ORD-24: dish 999 is not on restaurant 1's menu (SF-05.4)."""
        self.assert_refused_unchanged(self.order(order_body(line(999, 1))), 404, "NOT_FOUND")

    def test_ord_25_other_restaurants_dish_rejected(self):
        """ORD-25: dish 201 belongs to restaurant 2, not 1 (SF-05.4)."""
        self.assert_refused_unchanged(self.order(order_body(line(201, 1))), 404, "NOT_FOUND")

    def test_ord_26_unavailable_dish_rejects_whole_order(self):
        """ORD-26 (Loop 2 TC3): one unavailable line (103) rejects the order with 409."""
        response = self.order(order_body(line(101, 1), line(103, 1)))
        self.assert_refused_unchanged(response, 409, "DISH_UNAVAILABLE")
        self.assertIn("103", response.get_json()["error"]["message"])

    def test_ord_27_storage_failure_records_nothing(self):
        """ORD-27 (Loop 2 TC6): if the single write fails: 500, no details, nothing recorded."""
        with mock.patch("data_access.insert_order", side_effect=RuntimeError("disk")), \
                self.assertLogs("app", level="ERROR"):
            response = self.order(order_body())
        self.assert_refused_unchanged(response, 500, "INTERNAL_ERROR")
        self.assertNotIn("disk", response.get_data(as_text=True))

    def test_ord_32_unknown_user_reported_before_unavailable_dish(self):
        """ORD-32: unknown user plus unavailable dish 103 gives 404: the user is checked first."""
        response = self.order(order_body(line(103, 1), user_id=99))
        self.assert_refused_unchanged(response, 404, "NOT_FOUND")
        self.assertIn("User", response.get_json()["error"]["message"])

    def test_ord_35_total_above_browser_range_rejected(self):
        """ORD-35: 2 x 101 at price 9007199254740991 is refused: the total is too large."""
        self.update(101, {"price_cents": MAX_EXACT_CENTS, "available": True})
        self.before = stored_state()
        response = self.order(order_body(line(101, 2)))
        self.assert_refused_unchanged(response, 400, "INVALID_REQUEST")
        self.assertIn("total", response.get_json()["error"]["message"])


class OrderPromotionTotalTest(ApiTestCase):
    """The total is computed from rounded unit prices (Loop 2 H2)."""

    def test_ord_33_rounding_per_portion_then_multiplied(self):
        """ORD-33: 3 x (10% off 1245) is 3 x 1121 = 3363, not round(3361.5) = 3362."""
        self.update(101, {"price_cents": 1245, "available": True})
        pricing.set_promotion(1, 101, 10)
        self.assertEqual(self.order(order_body(line(101, 3))).status_code, 201)
        [mine], [theirs] = self.user_history(1), self.restaurant_history(1)
        self.assertEqual(mine, theirs)
        self.assertEqual(mine["items"][0]["unit_price_cents"], 1121)
        self.assertEqual(mine["total_cents"], 3363)

    def test_ord_34_highest_total_accepted(self):
        """ORD-34: 1 x 101 at price 9007199254740991 is the highest accepted total."""
        self.update(101, {"price_cents": MAX_EXACT_CENTS, "available": True})
        self.assertEqual(self.order(order_body(line(101, 1))).status_code, 201)
        self.assertEqual(self.user_history(1)[0]["total_cents"], MAX_EXACT_CENTS)


if __name__ == "__main__":
    unittest.main()
