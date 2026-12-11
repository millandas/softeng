"""OrderService: sole owner of orders. Validates, prices, snapshots and records.

All checks run before the single insert_order call, so a refused order records
nothing (SF-07). Both histories read the same stored snapshot, so they cannot
disagree and later menu or promotion changes cannot alter them (SF-08.3, SF-09).
"""
from collections import Counter
from datetime import datetime, timezone

import business
import data_access
import pricing
from results import is_id, is_int, ok, refused


def _system_clock() -> datetime:
    return datetime.now(timezone.utc)


# Source of the recording time. Tests replace it with a fixed time so that
# created_at (SF-06.7) can be checked exactly; it must return an aware datetime.
clock = _system_clock


def place_order(request) -> dict:
    """request: {"user_id", "restaurant_id", "items": [{"dish_id", "quantity"}]}.

    Success data: {"order_id": int}; effect: exactly one order recorded, holding the
    current names, unit prices (after promotion) and total. Refusals, with no effect:
    INVALID_REQUEST (shape, types, quantity 1-99, duplicates, empty order),
    NOT_FOUND (user, restaurant or dish), DISH_UNAVAILABLE.
    Extra keys such as a client total are ignored (SF-06.2).
    """
    problem = _request_problem(request)
    if problem:
        return refused("INVALID_REQUEST", problem)
    restaurant_id, items = request["restaurant_id"], request["items"]
    dishes = _ordered_dishes(request["user_id"], restaurant_id, items)
    if dishes["status"] == "refused":
        return dishes

    lines = [{"dish_id": dish["id"], "name": dish["name"], "quantity": item["quantity"],
              "unit_price_cents": pricing.unit_price_cents(restaurant_id, dish)}
             for item, dish in zip(items, dishes["data"])]
    order_id = data_access.insert_order({
        "user_id": request["user_id"], "restaurant_id": restaurant_id,
        "created_at": clock().astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "items": lines,
        "total_cents": sum(line["quantity"] * line["unit_price_cents"] for line in lines),
    })
    return ok({"order_id": order_id})


def orders_for_user(user_id) -> dict:
    """Newest first; INVALID_REQUEST for a bad id, NOT_FOUND for an unknown user."""
    if not is_id(user_id):
        return refused("INVALID_REQUEST", "user_id must be a positive integer.")
    if user_id not in {user["id"] for user in data_access.list_users()}:
        return refused("NOT_FOUND", "User not found.")
    return ok(data_access.list_orders(user_id=user_id))


def orders_for_restaurant(restaurant_id) -> dict:
    """Newest first; INVALID_REQUEST for a bad id, NOT_FOUND for an unknown restaurant."""
    menu = business.menu(restaurant_id)
    if menu["status"] == "refused":
        return menu
    return ok(data_access.list_orders(restaurant_id=restaurant_id))


def _request_problem(request) -> str | None:
    """Message describing why an OrderRequest is malformed (SF-05.1-3, 8-9), or None."""
    if not isinstance(request, dict):
        return "The body must be a JSON object."
    if not is_id(request.get("user_id")) or not is_id(request.get("restaurant_id")):
        return "user_id and restaurant_id must be positive integers."
    items = request.get("items")
    if not isinstance(items, list) or not items:
        return "An order must contain at least one line."
    problem = next(filter(None, map(_line_problem, items)), None)
    if problem:
        return problem
    repeated = [dish_id for dish_id, n in Counter(i["dish_id"] for i in items).items() if n > 1]
    if repeated:
        return f"Dish {repeated[0]} appears in several lines."
    return None


def _line_problem(item) -> str | None:
    """Message naming the malformed order line, or None."""
    if not isinstance(item, dict) or not is_id(item.get("dish_id")):
        return "Each line needs a positive integer dish_id."
    quantity = item.get("quantity")
    if not is_int(quantity) or not 1 <= quantity <= 99:
        return f"Quantity for dish {item['dish_id']} must be between 1 and 99."
    return None


def _ordered_dishes(user_id: int, restaurant_id: int, items: list) -> dict:
    """CT-05 result whose data is the current menu dish for each line, in line order.

    Refusals: NOT_FOUND (user, restaurant or dish), DISH_UNAVAILABLE (SF-05.4-7).
    """
    if user_id not in {user["id"] for user in data_access.list_users()}:
        return refused("NOT_FOUND", "User not found.")
    menu = business.menu(restaurant_id)
    if menu["status"] == "refused":
        return menu
    by_id = {dish["id"]: dish for dish in menu["data"]}
    dishes = []
    for item in items:
        dish = by_id.get(item["dish_id"])
        if dish is None:
            return refused("NOT_FOUND", f"Dish {item['dish_id']} not found in this restaurant.")
        if not dish["available"]:
            return refused("DISH_UNAVAILABLE",
                           f"Dish {dish['id']} ({dish['name']}) is unavailable.")
        dishes.append(dish)
    return ok(dishes)
