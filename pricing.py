"""PricingService, the only component that decides the price charged for one portion.

The Cycle 2 promotion rule is a percentage discount on one dish of one restaurant.
We round the discounted unit price to the nearest cent (halves rounded up) for each
portion, and the order total is then the sum of quantity x rounded unit price, which
means the total always matches the lines shown in both histories (Loop 2 report, H2).
Rounding the total instead would give, for example, 3362 cents rather than 3363 for
3 portions at 1245 with 10% off, and the lines would no longer add up.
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
    # Decimal rather than float, because a half cent must round up every time, while in
    # floats 165 * (1 - 0.30) gives 115.49999999999999 and would round down.
    discounted_cents = Decimal(dish["price_cents"]) * (100 - percent) / 100
    return int(discounted_cents.quantize(Decimal(1), rounding=ROUND_HALF_UP))
