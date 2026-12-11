"""Menu and reference-data operations (MenuService), independent of Flask.

Results follow CT-05 (see results.py). No state changes on refusal.
"""
import data_access
from results import is_id, is_int, ok, refused


def users() -> dict:
    """All selectable users (IF-01)."""
    return ok(data_access.list_users())


def restaurants() -> dict:
    """All restaurants (IF-02)."""
    return ok(data_access.list_restaurants())


def menu(restaurant_id: int) -> dict:
    """Return a business result without changing stored data.

    Success: {"status": "ok", "data": detached menu records}.
    Covered refusals: INVALID_REQUEST for an invalid identifier,
    NOT_FOUND for an unknown restaurant. No menu data is returned on refusal.
    HTTP responses belong to app.py; unexpected failures are not refusals.
    """
    if not is_id(restaurant_id):
        return refused("INVALID_REQUEST", "restaurant_id must be a positive integer.")
    try:
        dishes = data_access.read_menu(restaurant_id)
    except KeyError:
        return refused("NOT_FOUND", "Restaurant not found.")
    return ok(dishes)


def update_dish(restaurant_id: int, dish_id: int, update) -> dict:
    """Replace price and availability of one existing dish (SF-03).

    update: {"price_cents": int >= 0, "available": bool}; other keys are ignored,
    so the name can never change. Success data: the updated dish.
    Refusals: INVALID_REQUEST (bad ids, missing/mistyped fields, negative price),
    NOT_FOUND (unknown restaurant or dish). The menu is unchanged on refusal.
    """
    if not is_id(restaurant_id) or not is_id(dish_id):
        return refused("INVALID_REQUEST", "Identifiers must be positive integers.")
    problem = _update_problem(update)
    if problem:
        return refused("INVALID_REQUEST", problem)
    result = menu(restaurant_id)
    if result["status"] == "refused":
        return result
    dish = next((d for d in result["data"] if d["id"] == dish_id), None)
    if dish is None:
        return refused("NOT_FOUND", "Dish not found in this restaurant.")
    dish.update(price_cents=update["price_cents"], available=update["available"])
    data_access.replace_dish(restaurant_id, dish)
    return ok(dish)


def _update_problem(update) -> str | None:
    """Message describing why a MenuUpdate body is invalid, or None if it is valid."""
    if not isinstance(update, dict):
        return "The body must be a JSON object."
    price = update.get("price_cents")
    if not is_int(price) or price < 0:
        return "price_cents must be a nonnegative integer."
    if not isinstance(update.get("available"), bool):
        return "available must be a boolean."
    return None
