"""PricingService: the single owner of the price charged for one portion.

Cycle 2 promotion rule: a percentage discount on a given dish of a given restaurant.
The discounted unit price is rounded to the nearest cent, halves rounded up, per
portion; the order total is then the sum of quantity x rounded unit price, so both
histories always agree on the total (Loop 2 report, H2).
No promotion is configured by default, which is the baseline of SF-10.1.
"""
from decimal import Decimal, ROUND_HALF_UP

_promotions: dict[tuple[int, int], Decimal] = {}


def set_promotion(restaurant_id: int, dish_id: int, percent_off) -> None:
    """Apply percent_off (0-100, int or decimal string) to future orders of a dish."""
    percent = Decimal(str(percent_off))
    if not 0 <= percent <= 100:
        raise ValueError("percent_off must be between 0 and 100.")
    _promotions[(restaurant_id, dish_id)] = percent


def remove_promotion(restaurant_id: int, dish_id: int) -> None:
    """Stop discounting a dish for future orders; recorded orders keep their prices."""
    _promotions.pop((restaurant_id, dish_id), None)


def clear_promotions() -> None:
    """Return to the no-promotion baseline."""
    _promotions.clear()


def unit_price_cents(restaurant_id: int, dish: dict) -> int:
    """Authoritative price of one portion of a menu dish, in whole cents."""
    percent = _promotions.get((restaurant_id, dish["id"]), Decimal(0))
    exact = Decimal(dish["price_cents"]) * (100 - percent) / 100
    return int(exact.quantize(Decimal(1), rounding=ROUND_HALF_UP))
