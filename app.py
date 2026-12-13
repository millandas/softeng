"""HTTP layer: parse requests, call one business operation, translate its result (CT-05)."""
from flask import Flask, jsonify, request
from werkzeug.exceptions import BadRequest, HTTPException

import business
import orders

app = Flask(__name__, static_folder="static")

HTTP_STATUS = {"INVALID_REQUEST": 400, "NOT_FOUND": 404, "DISH_UNAVAILABLE": 409}

# Flask's own HTTP errors (unknown /api route, wrong method) in the contract's JSON shape.
FRAMEWORK_ERRORS = {404: ("NOT_FOUND", "Unknown API route."),
                    405: ("METHOD_NOT_ALLOWED", "This method is not allowed on this route.")}


def error(code: str, message: str, status: int):
    """Build the contract's JSON error response (section 5)."""
    return jsonify(error={"code": code, "message": message}), status


def respond(result: dict, success_status: int = 200, data=None):
    """Unwrap a success (optionally replacing its data) or map a refusal to HTTP."""
    if result["status"] == "refused":
        return error(result["reason"], result["message"], HTTP_STATUS[result["reason"]])
    return jsonify(result["data"] if data is None else data), success_status


def parse_id(text):
    """Path/query text to int; anything else is passed on for the business layer to refuse."""
    try:
        return int(text)
    except (TypeError, ValueError):
        return text


def json_body():
    """Return (body, None) or (None, error response) for a mutation (IF-04, IF-05)."""
    if not request.is_json:
        return None, error("UNSUPPORTED_MEDIA_TYPE", "Send the body as application/json.", 415)
    try:
        body = request.get_json()
    except BadRequest:
        return None, error("INVALID_REQUEST", "The body is not valid JSON.", 400)
    # Valid JSON that is not an object (null, an array...) is refused by the business layer.
    return body, None


@app.before_request
def log_api_call():
    """Print each API call, as the supplied starter did."""
    if request.path.startswith("/api/"):
        print(request.method, request.path, dict(request.args),
              request.get_json(silent=True), flush=True)


@app.errorhandler(Exception)
def unexpected_error(exc):
    """Unexpected failures become a 500 without internal details.

    Flask's HTTP errors keep their status; on /api paths they use the JSON error shape
    (contract section 2: all API responses are JSON). Page routes keep Flask's default.
    """
    if isinstance(exc, HTTPException):
        if not request.path.startswith("/api/"):
            return exc
        fallback = "INVALID_REQUEST" if exc.code < 500 else "INTERNAL_ERROR"
        code, message = FRAMEWORK_ERRORS.get(exc.code, (fallback, exc.description))
        return error(code, message, exc.code)
    app.logger.exception("Unexpected error")
    return error("INTERNAL_ERROR", "An internal error occurred.", 500)


@app.get("/")
def frontend():
    """Client workspace."""
    return app.send_static_file("client.html")


@app.get("/restaurant")
def restaurant_frontend():
    """Restaurant workspace."""
    return app.send_static_file("restaurant.html")


@app.get("/api/users")
def users():
    """IF-01 - GET /api/users"""
    return respond(business.users())


@app.get("/api/restaurants")
def restaurants():
    """IF-02 - GET /api/restaurants"""
    return respond(business.restaurants())


@app.get("/api/restaurants/<restaurant_id>/menu")
def menu(restaurant_id):
    """IF-03 - GET /api/restaurants/{restaurant_id}/menu"""
    return respond(business.menu(parse_id(restaurant_id)))


@app.post("/api/restaurants/<restaurant_id>/menu/<dish_id>")
def update_menu(restaurant_id, dish_id):
    """IF-04 - POST /api/restaurants/{restaurant_id}/menu/{dish_id}"""
    body, failure = json_body()
    if failure:
        return failure
    return respond(business.update_dish(parse_id(restaurant_id), parse_id(dish_id), body),
                   data={"ok": True})


@app.post("/api/orders")
def create_order():
    """IF-05 - POST /api/orders"""
    body, failure = json_body()
    if failure:
        return failure
    return respond(orders.place_order(body), 201)


@app.get("/api/orders")
def user_orders():
    """IF-06 - GET /api/orders?user_id=..."""
    return respond(orders.orders_for_user(parse_id(request.args.get("user_id"))))


@app.get("/api/restaurants/<restaurant_id>/orders")
def restaurant_orders(restaurant_id):
    """IF-07 - GET /api/restaurants/{restaurant_id}/orders"""
    return respond(orders.orders_for_restaurant(parse_id(restaurant_id)))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
