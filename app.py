"""HTTP layer of the backend, which reads the request, calls one business operation and
turns the CT-05 result it gets back into a JSON response with the right status code.

No business rule lives here, so the same rules can be tested without Flask.
"""
import os
import threading

from flask import Flask, jsonify, request
from werkzeug.exceptions import BadRequest, HTTPException

import business
import orders

app = Flask(__name__, static_folder="static")

# Port 5000, Flask's usual default, is taken on macOS by the AirPlay Receiver, which
# listens on every address and answers 403, so http://localhost:5000 would reach it.
DEFAULT_PORT = 8000

_request_lock = threading.Lock()


def _one_request_at_a_time(wsgi_app):
    """Run each request alone. CT-02 and the data contract (section 2) assume sequential
    calls, but Flask serves requests in parallel threads, so without this a menu update
    could land between an order's availability check and its recording."""
    def run_alone(environ, start_response):
        with _request_lock:
            return wsgi_app(environ, start_response)
    return run_alone


app.wsgi_app = _one_request_at_a_time(app.wsgi_app)

STATUS_BY_REFUSAL_REASON = {"INVALID_REQUEST": 400, "NOT_FOUND": 404, "DISH_UNAVAILABLE": 409}

# Flask answers an unknown route or a wrong method with an HTML page, which the client
# pages cannot read, so on /api paths we replace it with the contract's JSON error shape.
FRAMEWORK_ERRORS = {404: ("NOT_FOUND", "Unknown API route."),
                    405: ("METHOD_NOT_ALLOWED", "This method is not allowed on this route.")}


def error(code: str, message: str, status: int):
    """JSON error response in the shape of contract section 5."""
    return jsonify(error={"code": code, "message": message}), status


def respond(result: dict, success_status: int = 200, success_body=None):
    """Send the data of a success, or success_body when the contract asks for a fixed
    reply (IF-04 answers {"ok": true}), and map a refusal to its HTTP status."""
    if result["status"] == "refused":
        reason = result["reason"]
        return error(reason, result["message"], STATUS_BY_REFUSAL_REASON[reason])
    return jsonify(result["data"] if success_body is None else success_body), success_status


def is_api_path(path: str) -> bool:
    """True for /api itself and everything below it."""
    return path == "/api" or path.startswith("/api/")


def parse_id(text):
    """Turn a path or query value made only of ASCII digits into an int. Anything else is
    passed on unchanged, so the business layer gives the same refusal as for a bad JSON id.

    int() alone is too lenient, as it also accepts spaces, a sign, underscores between
    digits ("1_0" is 10) and non-ASCII digits.
    """
    if isinstance(text, str) and text.isascii() and text.isdigit():
        try:
            return int(text)
        except ValueError:  # more digits than Python converts by default
            pass
    return text


def read_json_body():
    """Return (body, None), or (None, error response) when the body cannot be read
    (IF-04, IF-05)."""
    if not request.is_json:
        return None, error("UNSUPPORTED_MEDIA_TYPE", "Send the body as application/json.", 415)
    try:
        body = request.get_json()
    except BadRequest:
        return None, error("INVALID_REQUEST", "The body is not valid JSON.", 400)
    # Valid JSON that is not an object (null, an array) still goes through, because the
    # business layer already refuses it with a clearer message.
    return body, None


@app.before_request
def log_api_call():
    """Print each API call, as the supplied starter did, which helps during the demo."""
    if is_api_path(request.path):
        print(request.method, request.path, dict(request.args),
              request.get_json(silent=True), flush=True)


@app.errorhandler(Exception)
def unexpected_error(exception):
    """Turn an unexpected failure into a 500 that does not leak internal details.

    Flask's own HTTP errors keep their status. On /api paths they also take the JSON
    error shape, because contract section 2 says every API response is JSON, while the
    page routes keep Flask's default HTML.
    """
    if isinstance(exception, HTTPException):
        if not is_api_path(request.path):
            return exception
        fallback_code = "INVALID_REQUEST" if exception.code < 500 else "INTERNAL_ERROR"
        code, message = FRAMEWORK_ERRORS.get(exception.code,
                                             (fallback_code, exception.description))
        return error(code, message, exception.code)
    app.logger.exception("Unexpected error")
    return error("INTERNAL_ERROR", "An internal error occurred.", 500)


@app.get("/")
def client_page():
    """Client workspace."""
    return app.send_static_file("client.html")


@app.get("/restaurant")
def restaurant_page():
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
    body, body_error = read_json_body()
    if body_error:
        return body_error
    return respond(business.update_dish(parse_id(restaurant_id), parse_id(dish_id), body),
                   success_body={"ok": True})


@app.post("/api/orders")
def create_order():
    """IF-05 - POST /api/orders"""
    body, body_error = read_json_body()
    if body_error:
        return body_error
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
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", DEFAULT_PORT)))
