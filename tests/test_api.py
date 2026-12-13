"""API - behaviour common to every route (contract 2, 5; CT-02).

JSON errors outside the seven endpoints, identifier parsing and request sequencing.
"""
import threading
import unittest
from unittest import mock

import pricing
from app import app
from tests.support import ApiTestCase, line, order_body


class ApiErrorShapeTest(ApiTestCase):
    """Every /api response is JSON, even when no endpoint matches; nothing changes."""

    def setUp(self):
        super().setUp()
        self.record_earlier_order()

    def test_api_01_unknown_route_is_json_404(self):
        """API-01: GET /api/nope gives 404 NOT_FOUND as JSON, not an HTML page."""
        response = self.client.get("/api/nope")
        self.assertEqual(response.content_type, "application/json")
        self.assert_refused_unchanged(response, 404, "NOT_FOUND")

    def test_api_02_wrong_method_is_json_405(self):
        """API-02: PUT /api/orders gives 405 METHOD_NOT_ALLOWED as JSON; nothing recorded."""
        response = self.client.put("/api/orders", json={})
        self.assertEqual(response.content_type, "application/json")
        self.assert_refused_unchanged(response, 405, "METHOD_NOT_ALLOWED")

    def test_api_03_pages_still_served(self):
        """API-03: the two workspaces are still served as HTML at / and /restaurant."""
        for path in ("/", "/restaurant"):
            response = self.client.get(path)
            self.assertEqual(response.status_code, 200, path)
            self.assertIn("text/html", response.content_type)
            response.close()

    def test_api_04_api_root_is_json_404(self):
        """API-04: GET /api, without a trailing slash, gives 404 NOT_FOUND as JSON."""
        response = self.client.get("/api")
        self.assertEqual(response.content_type, "application/json")
        self.assert_refused_unchanged(response, 404, "NOT_FOUND")

    def test_api_05_identifiers_are_plain_digits(self):
        """API-05: ids with a space, sign, underscore or non-ASCII digit give 400."""
        for url in ("/api/restaurants/%201/menu", "/api/restaurants/+1/menu",
                    "/api/restaurants/1_0/menu", "/api/restaurants/%D9%A1/menu",
                    "/api/restaurants/%201/orders", "/api/orders?user_id=%2B1",
                    "/api/orders?user_id=1%20"):
            with self.subTest(url=url):
                self.assert_refused_unchanged(self.client.get(url), 400, "INVALID_REQUEST")
        self.assert_refused_unchanged(
            self.update(101, {"price_cents": 1, "available": True}, restaurant_id="%201"),
            400, "INVALID_REQUEST")


class RequestSequencingTest(ApiTestCase):
    """Requests run one at a time, as CT-02 and the data contract (section 2) assume."""

    def test_api_06_update_waits_for_order_in_progress(self):
        """API-06: a menu update sent during an order runs only once it is recorded."""
        update_statuses = []
        update = threading.Thread(target=lambda: update_statuses.append(
            app.test_client().post("/api/restaurants/1/menu/102",
                                   json={"price_cents": 650, "available": False}).status_code))
        update_ran_during_order = []
        real_unit_price = pricing.unit_price_cents

        def price_while_update_arrives(restaurant_id, dish):
            if not update_ran_during_order:
                update.start()
                update.join(timeout=0.5)
                update_ran_during_order.append(not update.is_alive())
            return real_unit_price(restaurant_id, dish)

        with mock.patch("pricing.unit_price_cents", side_effect=price_while_update_arrives):
            response = self.order(order_body(line(102, 1)))
        update.join(timeout=5)
        self.assertEqual(update_ran_during_order, [False])
        self.assertEqual((response.status_code, update_statuses), (201, [200]))
        self.assertFalse(self.menu(1)[1]["available"])


if __name__ == "__main__":
    unittest.main()
