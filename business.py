"""MenuService, which owns the users, restaurants and menus, and does not depend on Flask.

Every function returns a CT-05 result (see results.py), and a refusal never changes
stored data.
"""
import data_access
from results import MAX_EXACT_CENTS, is_id, is_int, ok, refused


def users() -> dict:
    """All selectable users (IF-01)."""
    return ok(data_access.list_users())


def restaurants() -> dict:
    """All restaurants (IF-02)."""
    return ok(data_access.list_restaurants())


def menu(restaurant_id: int) -> dict:
    """Menu of one restaurant, read without changing stored data.

    Success data: the menu records, detached from storage, so a caller can edit them
    without touching the menu. Refusals: INVALID_REQUEST for an id that is not a
    positive integer, NOT_FOUND for an unknown restaurant, with no menu data in either
    case. Unexpected failures are not refusals, they go up to app.py.
    """
    if not is_id(restaurant_id):
        return refused("INVALID_REQUEST", "restaurant_id must be a positive integer.")
    try:
        dishes = data_access.read_menu(restaurant_id)
    except KeyError:
        return refused("NOT_FOUND", "Restaurant not found.")
    return ok(dishes)


def update_dish(restaurant_id: int, dish_id: int, menu_update) -> dict:
    """Replace the price and availability of one existing dish (SF-03).

    menu_update is {"price_cents": int from 0 to MAX_EXACT_CENTS, "available": bool}.
    Other keys are ignored, which means the name can never change. Success data: the
    updated dish. Refusals: INVALID_REQUEST (bad ids, missing or mistyped fields, price
    out of range),
    NOT_FOUND (unknown restaurant, or dish not in that restaurant). The menu is
    unchanged on refusal.
    """
    if not is_id(restaurant_id) or not is_id(dish_id):
        return refused("INVALID_REQUEST", "Identifiers must be positive integers.")
    problem = _menu_update_problem(menu_update)
    if problem:
        return refused("INVALID_REQUEST", problem)
    menu_result = menu(restaurant_id)
    if menu_result["status"] == "refused":
        return menu_result
    dish = next((candidate for candidate in menu_result["data"]
                 if candidate["id"] == dish_id), None)
    if dish is None:
        return refused("NOT_FOUND", "Dish not found in this restaurant.")
    # The dish is a detached copy, so nothing is stored until replace_dish below.
    dish.update(price_cents=menu_update["price_cents"], available=menu_update["available"])
    data_access.replace_dish(restaurant_id, dish)
    return ok(dish)


def _menu_update_problem(menu_update) -> str | None:
    """Message saying why a MenuUpdate body is invalid, or None if it is valid."""
    if not isinstance(menu_update, dict):
        return "The body must be a JSON object."
    price = menu_update.get("price_cents")
    if not is_int(price) or not 0 <= price <= MAX_EXACT_CENTS:
        return f"price_cents must be an integer from 0 to {MAX_EXACT_CENTS}."
    if not isinstance(menu_update.get("available"), bool):
        return "available must be a boolean."
    return None
