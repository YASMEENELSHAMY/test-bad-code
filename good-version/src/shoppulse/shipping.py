from decimal import Decimal

BASE_SHIPPING_RATES = {
    "US": [(Decimal("1"), Decimal("5")), (Decimal("5"), Decimal("15")), (Decimal("10"), Decimal("25"))],
    "EG": [(Decimal("1"), Decimal("3")), (Decimal("5"), Decimal("9")), (Decimal("10"), Decimal("18"))],
    "UK": [(Decimal("1"), Decimal("7")), (Decimal("5"), Decimal("17")), (Decimal("10"), Decimal("29"))],
}
FALLBACK_COSTS = {"US": Decimal("50"), "EG": Decimal("40"), "UK": Decimal("60"), "default": Decimal("140")}
STANDARD_DAYS = {"US": 3, "EG": 2, "UK": 4}
FRAGILE_SURCHARGE = Decimal("12")


def calculate_shipping(country: str, weight: Decimal, fragile: bool = False, express: bool = False) -> Decimal:
    if weight < Decimal("0"):
        raise ValueError("weight cannot be negative")

    cost = _base_shipping_cost(country, weight)
    if fragile:
        cost += FRAGILE_SURCHARGE
    if express:
        cost *= Decimal("2")
    return cost


def _base_shipping_cost(country: str, weight: Decimal) -> Decimal:
    for limit, cost in BASE_SHIPPING_RATES.get(country, []):
        if weight < limit:
            return cost
    return FALLBACK_COSTS.get(country, FALLBACK_COSTS["default"])


def estimate_shipping_days(country: str, express: bool = False) -> int:
    return 1 if express else STANDARD_DAYS.get(country, 14)


def track_package(status: str) -> str:
    active_statuses = {"delivered", "in_transit"}
    return "active" if status in active_statuses else "unknown"
