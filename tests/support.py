"""Shared fixture for the HTTP integration tests.

Every test starts from the seed data, with no promotion and a fixed clock, and
restores that state afterwards even if it fails, so it gives the same verdict
alone, in the suite or in any order.
"""
import unittest
from datetime import datetime, timezone
from unittest import mock

import data_access
import pricing
from app import app

FIXED_NOW = datetime(2026, 10, 7, 12, 0, tzinfo=timezone.utc)
FIXED_CREATED_AT = "2026-10-07T12:00:00Z"

# An order recorded before the test, written through the data contract (DA-05).
EARLIER_ORDER = {
    "user_id": 1, "restaurant_id": 1, "created_at": "2026-10-01T09:00:00Z",
    "items": [{"dish_id": 102, "name": "Soup", "quantity": 1, "unit_price_cents": 650}],
    "total_cents": 650,
}


def line(dish_id, quantity):
    """One OrderRequest line."""
    return {"dish_id": dish_id, "quantity": quantity}


def order_body(*lines, user_id=1, restaurant_id=1):
    """An OrderRequest; by default 2 x Vegetable bowl (101) + 1 x Soup (102) at restaurant 1."""
    return {"user_id": user_id, "restaurant_id": restaurant_id,
            "items": list(lines) or [line(101, 2), line(102, 1)]}


def stored_state():
    """Every menu and every history, read back from storage."""
    return {
        "menus": [data_access.read_menu(restaurant["id"])
                  for restaurant in data_access.list_restaurants()],
        "user_orders": [data_access.list_orders(user_id=user["id"])
                        for user in data_access.list_users()],
        "restaurant_orders": [data_access.list_orders(restaurant_id=restaurant["id"])
                              for restaurant in data_access.list_restaurants()],
    }


class ApiTestCase(unittest.TestCase):
    """Seed data, no promotion, fixed clock, a fresh test client."""

    def setUp(self):
        data_access.reset()
        pricing.clear_promotions()
        self.addCleanup(data_access.reset)
        self.addCleanup(pricing.clear_promotions)
        fixed_clock = mock.patch("orders.clock", return_value=FIXED_NOW)
        fixed_clock.start()
        self.addCleanup(fixed_clock.stop)
        self.client = app.test_client()
        self.before = None

    def order(self, body):
        """Submit an order (IF-05)."""
        return self.client.post("/api/orders", json=body)

    def user_history(self, user_id=1):
        """Customer history (IF-06)."""
        return self.client.get(f"/api/orders?user_id={user_id}").get_json()

    def restaurant_history(self, restaurant_id=1):
        """Restaurant incoming orders (IF-07)."""
        return self.client.get(f"/api/restaurants/{restaurant_id}/orders").get_json()

    def menu(self, restaurant_id=1):
        """Current menu (IF-03)."""
        return self.client.get(f"/api/restaurants/{restaurant_id}/menu").get_json()

    def update(self, dish_id, body, restaurant_id=1):
        """Menu update (IF-04)."""
        return self.client.post(f"/api/restaurants/{restaurant_id}/menu/{dish_id}", json=body)

    def post_text(self, path):
        """A mutation sent as text/plain instead of JSON."""
        return self.client.post(path, data="x", content_type="text/plain")

    def record_earlier_order(self):
        """Fixture for rejections: one order already recorded, then remember the state."""
        data_access.insert_order(EARLIER_ORDER)
        self.before = stored_state()

    def assert_refused(self, response, status, code):
        """The response is the contract's JSON error with this status and code."""
        self.assertEqual(response.status_code, status, response.get_json())
        self.assertEqual(response.get_json()["error"]["code"], code)
        self.assertTrue(response.get_json()["error"]["message"])

    def assert_refused_unchanged(self, response, status, code):
        """Refused, and no menu or history changed, earlier order included (SF-07)."""
        self.assert_refused(response, status, code)
        self.assertEqual(stored_state(), self.before)
