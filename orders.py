"""OrderService, the only component that creates orders, which validates a request,
prices each line, takes a snapshot of names and prices and records it.

Every check runs before the single insert_order call, so a refused order records
nothing (SF-07). Both histories read that same stored snapshot, which means they
cannot disagree, and later menu or promotion changes cannot alter them (SF-08.3, SF-09).
"""
from collections import Counter
from datetime import datetime, timezone

import business
import data_access
import pricing
from results import MAX_EXACT_CENTS, is_id, is_int, ok, refused


def _system_clock() -> datetime:
    return datetime.now(timezone.utc)


# Where the recording time comes from. The tests replace it with a fixed time so that
# created_at (SF-06.7) can be checked exactly, and it must return an aware datetime.
clock = _system_clock


def place_order(order_request) -> dict:
    """order_request is {"user_id", "restaurant_id", "items": [{"dish_id", "quantity"}]}.

    Success data: {"order_id": int}, with exactly one order recorded, holding the current
    names, unit prices (after promotion) and total. Refusals, with no effect:
    INVALID_REQUEST (shape, types, quantity 1-99, duplicate dishes, empty order, or a
    total above MAX_EXACT_CENTS), NOT_FOUND (user, restaurant or dish), DISH_UNAVAILABLE.
    Extra keys, such as a total computed by the client, are ignored (SF-06.2).
    """
    problem = _order_request_problem(order_request)
    if problem:
        return refused("INVALID_REQUEST", problem)
    restaurant_id = order_request["restaurant_id"]
    requested_lines = order_request["items"]
    dishes_result = _ordered_dishes(order_request["user_id"], restaurant_id, requested_lines)
    if dishes_result["status"] == "refused":
        return dishes_result

    # Prices come from the menu as it is now, not from what the page loaded earlier,
    # and PricingService rounds each portion before we multiply by the quantity.
    recorded_lines = [
        {"dish_id": dish["id"], "name": dish["name"], "quantity": requested["quantity"],
         "unit_price_cents": pricing.unit_price_cents(restaurant_id, dish)}
        for requested, dish in zip(requested_lines, dishes_result["data"])]
    total_cents = sum(line["quantity"] * line["unit_price_cents"] for line in recorded_lines)
    if total_cents > MAX_EXACT_CENTS:
        return refused("INVALID_REQUEST",
                       f"The order total would exceed {MAX_EXACT_CENTS} cents.")
    order_id = data_access.insert_order({
        "user_id": order_request["user_id"], "restaurant_id": restaurant_id,
        "created_at": clock().astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "items": recorded_lines,
        "total_cents": total_cents,
    })
    return ok({"order_id": order_id})


def orders_for_user(user_id) -> dict:
    """Newest first. INVALID_REQUEST for a bad id, NOT_FOUND for an unknown user."""
    if not is_id(user_id):
        return refused("INVALID_REQUEST", "user_id must be a positive integer.")
    if user_id not in {user["id"] for user in data_access.list_users()}:
        return refused("NOT_FOUND", "User not found.")
    return ok(data_access.list_orders(user_id=user_id))


def orders_for_restaurant(restaurant_id) -> dict:
    """Newest first. INVALID_REQUEST for a bad id, NOT_FOUND for an unknown restaurant."""
    # Reading the menu is the cheapest way to get both refusals with MenuService's
    # exact wording, rather than repeating the checks here.
    menu_result = business.menu(restaurant_id)
    if menu_result["status"] == "refused":
        return menu_result
    return ok(data_access.list_orders(restaurant_id=restaurant_id))


def _order_request_problem(order_request) -> str | None:
    """Message saying why an OrderRequest is malformed (SF-05.1-3, 8-9), or None."""
    if not isinstance(order_request, dict):
        return "The body must be a JSON object."
    if not is_id(order_request.get("user_id")) or not is_id(order_request.get("restaurant_id")):
        return "user_id and restaurant_id must be positive integers."
    requested_lines = order_request.get("items")
    if not isinstance(requested_lines, list) or not requested_lines:
        return "An order must contain at least one line."
    problem = next(filter(None, map(_order_line_problem, requested_lines)), None)
    if problem:
        return problem
    lines_per_dish = Counter(line["dish_id"] for line in requested_lines)
    repeated_dishes = [dish_id for dish_id, count in lines_per_dish.items() if count > 1]
    if repeated_dishes:
        return f"Dish {repeated_dishes[0]} appears in several lines."
    return None


def _order_line_problem(requested_line) -> str | None:
    """Message naming the malformed order line, or None."""
    if not isinstance(requested_line, dict) or not is_id(requested_line.get("dish_id")):
        return "Each line needs a positive integer dish_id."
    quantity = requested_line.get("quantity")
    if not is_int(quantity) or not 1 <= quantity <= 99:
        return f"Quantity for dish {requested_line['dish_id']} must be between 1 and 99."
    return None


def _ordered_dishes(user_id: int, restaurant_id: int, requested_lines: list) -> dict:
    """CT-05 result whose data is the current menu dish of each line, in line order.

    Refusals: NOT_FOUND (user, restaurant or dish), DISH_UNAVAILABLE (SF-05.4-7).
    The first unavailable dish refuses the whole order, as there is no partial recording.
    """
    if user_id not in {user["id"] for user in data_access.list_users()}:
        return refused("NOT_FOUND", "User not found.")
    menu_result = business.menu(restaurant_id)
    if menu_result["status"] == "refused":
        return menu_result
    menu_by_dish_id = {dish["id"]: dish for dish in menu_result["data"]}
    dishes = []
    for requested_line in requested_lines:
        dish = menu_by_dish_id.get(requested_line["dish_id"])
        if dish is None:
            return refused("NOT_FOUND",
                           f"Dish {requested_line['dish_id']} not found in this restaurant.")
        if not dish["available"]:
            return refused("DISH_UNAVAILABLE",
                           f"Dish {dish['id']} ({dish['name']}) is unavailable.")
        dishes.append(dish)
    return ok(dishes)
