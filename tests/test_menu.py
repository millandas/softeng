"""MENU - reference data, menu consultation and menu updates (SF-02, SF-03; IF-01 to IF-04)."""
import unittest

import data_access
from tests.support import ApiTestCase, stored_state

VALID_UPDATE = {"price_cents": 100, "available": True}
# Number.MAX_SAFE_INTEGER: the largest integer a browser's JSON number holds exactly.
MAX_EXACT_CENTS = 9007199254740991


class MenuReadTest(ApiTestCase):
    """Reading users, restaurants and menus changes nothing."""

    def test_menu_01_users_listed(self):
        """MENU-01: IF-01 returns the three seeded users."""
        self.assertEqual(self.client.get("/api/users").get_json(), data_access.list_users())

    def test_menu_02_restaurants_listed(self):
        """MENU-02: IF-02 returns the two seeded restaurants."""
        self.assertEqual(self.client.get("/api/restaurants").get_json(),
                         data_access.list_restaurants())

    def test_menu_03_menu_read_changes_nothing(self):
        """MENU-03: IF-03 returns the restaurant's dishes; storage is unchanged (SF-02)."""
        before = stored_state()
        self.assertEqual(self.menu(2), [
            {"id": 201, "name": "Sandwich", "price_cents": 800, "available": True},
            {"id": 202, "name": "Salad", "price_cents": 950, "available": True}])
        self.assertEqual(stored_state(), before)

    def test_menu_04_non_numeric_restaurant_rejected(self):
        """MENU-04: /restaurants/abc/menu gives 400 INVALID_REQUEST."""
        self.assert_refused(self.client.get("/api/restaurants/abc/menu"), 400, "INVALID_REQUEST")

    def test_menu_05_unknown_restaurant_rejected(self):
        """MENU-05: /restaurants/99/menu gives 404 NOT_FOUND."""
        self.assert_refused(self.client.get("/api/restaurants/99/menu"), 404, "NOT_FOUND")


class MenuUpdateTest(ApiTestCase):
    """Accepted updates change exactly one dish and are visible on reread."""

    def test_menu_06_update_visible_and_only_that_dish(self):
        """MENU-06: new price and availability are reread; name and other dishes kept."""
        before = stored_state()
        response = self.update(101, {"price_cents": 1300, "available": False, "name": "Hacked"})
        self.assertEqual((response.status_code, response.get_json()), (200, {"ok": True}))
        after = stored_state()
        self.assertEqual(after["menus"][0][0], {"id": 101, "name": "Vegetable bowl",
                                                "price_cents": 1300, "available": False})
        self.assertEqual(after["menus"][0][1:], before["menus"][0][1:])
        self.assertEqual(after["menus"][1], before["menus"][1])

    def test_menu_07_zero_price_accepted(self):
        """MENU-07: price 0 is the last accepted price (SF-03.4)."""
        self.assertEqual(self.update(101, {"price_cents": 0, "available": True}).status_code, 200)
        self.assertEqual(self.menu(1)[0]["price_cents"], 0)

    def test_menu_18_update_in_restaurant_2_only(self):
        """MENU-18: updating dish 201 of restaurant 2 leaves restaurant 1 unchanged (SF-03.6)."""
        before = stored_state()
        self.assertEqual(self.update(201, {"price_cents": 850, "available": False},
                                     restaurant_id=2).status_code, 200)
        after = stored_state()
        self.assertEqual(after["menus"][1][0], {"id": 201, "name": "Sandwich",
                                                "price_cents": 850, "available": False})
        self.assertEqual(after["menus"][0], before["menus"][0])

    def test_menu_20_highest_price_accepted(self):
        """MENU-20: price 9007199254740991 is the last accepted price, reread exactly."""
        response = self.update(101, {"price_cents": MAX_EXACT_CENTS, "available": True})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.menu(1)[0]["price_cents"], MAX_EXACT_CENTS)


class MenuUpdateRejectionTest(ApiTestCase):
    """Rejected updates leave every menu and history unchanged (SF-03.9, SF-03.10)."""

    def setUp(self):
        super().setUp()
        self.record_earlier_order()

    def test_menu_08_negative_price_rejected(self):
        """MENU-08: price -1 is the first rejected price."""
        self.assert_refused_unchanged(self.update(101, {"price_cents": -1, "available": True}),
                                      400, "INVALID_REQUEST")

    def test_menu_09_non_integer_price_rejected(self):
        """MENU-09: price 12.5 is not whole cents."""
        self.assert_refused_unchanged(self.update(101, {"price_cents": 12.5, "available": True}),
                                      400, "INVALID_REQUEST")

    def test_menu_10_boolean_price_rejected(self):
        """MENU-10: price true is not an integer."""
        self.assert_refused_unchanged(self.update(101, {"price_cents": True, "available": True}),
                                      400, "INVALID_REQUEST")

    def test_menu_11_non_boolean_availability_rejected(self):
        """MENU-11: available "yes" is not a boolean."""
        self.assert_refused_unchanged(self.update(101, {"price_cents": 100, "available": "yes"}),
                                      400, "INVALID_REQUEST")

    def test_menu_12_missing_field_rejected(self):
        """MENU-12: price and availability must be sent together (SF-03.3)."""
        self.assert_refused_unchanged(self.update(101, {"price_cents": 100}),
                                      400, "INVALID_REQUEST")

    def test_menu_13_unknown_dish_rejected(self):
        """MENU-13: dish 999 does not exist."""
        self.assert_refused_unchanged(self.update(999, VALID_UPDATE), 404, "NOT_FOUND")

    def test_menu_14_other_restaurants_dish_rejected(self):
        """MENU-14: dish 201 belongs to restaurant 2, not 1 (SF-02.3)."""
        self.assert_refused_unchanged(self.update(201, VALID_UPDATE), 404, "NOT_FOUND")

    def test_menu_15_unknown_restaurant_rejected(self):
        """MENU-15: restaurant 99 does not exist."""
        self.assert_refused_unchanged(self.update(101, VALID_UPDATE, restaurant_id=99),
                                      404, "NOT_FOUND")

    def test_menu_16_non_numeric_dish_rejected(self):
        """MENU-16: dish id abc gives 400 INVALID_REQUEST."""
        self.assert_refused_unchanged(self.update("abc", VALID_UPDATE), 400, "INVALID_REQUEST")

    def test_menu_17_non_json_body_rejected(self):
        """MENU-17: a text/plain body gives 415 UNSUPPORTED_MEDIA_TYPE."""
        self.assert_refused_unchanged(self.post_text("/api/restaurants/1/menu/101"),
                                      415, "UNSUPPORTED_MEDIA_TYPE")

    def test_menu_19_null_body_rejected(self):
        """MENU-19: a JSON null body is not a MenuUpdate object."""
        response = self.client.post("/api/restaurants/1/menu/101", data="null",
                                    content_type="application/json")
        self.assert_refused_unchanged(response, 400, "INVALID_REQUEST")

    def test_menu_21_price_above_browser_range_rejected(self):
        """MENU-21: price 9007199254740992 is the first rejected price (the pages lose cents)."""
        response = self.update(101, {"price_cents": MAX_EXACT_CENTS + 1, "available": True})
        self.assert_refused_unchanged(response, 400, "INVALID_REQUEST")


if __name__ == "__main__":
    unittest.main()
