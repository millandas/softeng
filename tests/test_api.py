"""API - responses common to every route: JSON errors outside the seven endpoints (contract 2, 5)."""
import unittest

from tests.support import ApiTestCase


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


if __name__ == "__main__":
    unittest.main()
