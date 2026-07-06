from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal, ROUND_HALF_UP

TAX_RATE = Decimal("0.14")
TIER_DISCOUNTS = {
    "gold": Decimal("0.20"),
    "silver": Decimal("0.10"),
    "bronze": Decimal("0.00"),
}
COUPON_FIXED_DISCOUNTS = {"SAVE10": Decimal("10.00")}
COUPON_PERCENT_DISCOUNTS = {"VIP": Decimal("0.15")}
SENIOR_DISCOUNT = Decimal("10.00")
SENIOR_AGE = 65


@dataclass(frozen=True)
class Item:
    sku: str
    price: Decimal
    quantity: int
    category: str = "general"

    def line_total(self) -> Decimal:
        if self.quantity < 0:
            raise ValueError("quantity cannot be negative")
        if self.price < Decimal("0"):
            raise ValueError("price cannot be negative")
        return self.price * self.quantity


@dataclass(frozen=True)
class Customer:
    identifier: str
    tier: str = "bronze"
    age: int = 18
    has_app: bool = False


@dataclass(frozen=True)
class Order:
    customer: Customer
    items: tuple[Item, ...] = field(default_factory=tuple)
    status: str = "new"


def money(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def format_currency(value: Decimal) -> str:
    return f"${money(value)}"


def subtotal(items: tuple[Item, ...]) -> Decimal:
    return sum((item.line_total() for item in items), Decimal("0.00"))


def tier_discount(customer: Customer, amount: Decimal) -> Decimal:
    return amount * TIER_DISCOUNTS.get(customer.tier, Decimal("0.00"))


def coupon_discount(coupons: tuple[str, ...], amount_after_tier: Decimal) -> Decimal:
    fixed = sum((COUPON_FIXED_DISCOUNTS.get(code, Decimal("0.00")) for code in coupons), Decimal("0.00"))
    percent = sum(
        (amount_after_tier * COUPON_PERCENT_DISCOUNTS.get(code, Decimal("0.00")) for code in coupons),
        Decimal("0.00"),
    )
    return fixed + percent


def age_discount(customer: Customer) -> Decimal:
    return SENIOR_DISCOUNT if customer.age > SENIOR_AGE else Decimal("0.00")


def calculate_invoice(order: Order, coupons: tuple[str, ...] = ()) -> Decimal:
    base_amount = subtotal(order.items)
    discounted_amount = base_amount - tier_discount(order.customer, base_amount)
    discounted_amount -= coupon_discount(coupons, discounted_amount)
    discounted_amount -= age_discount(order.customer)
    taxable_amount = max(discounted_amount, Decimal("0.00"))
    return money(taxable_amount * (Decimal("1.00") + TAX_RATE))


def refund_amount(order: Order, reason: str) -> Decimal:
    refund_rates = {
        "late": Decimal("0.25"),
        "damaged": Decimal("0.50"),
        "lost": Decimal("1.00"),
    }
    return money(calculate_invoice(order) * refund_rates.get(reason, Decimal("0.00")))


def customer_discount(customer: Customer, cart: tuple[Item, ...]) -> Decimal:
    amount = subtotal(cart)
    app_bonus = Decimal("5.00") if customer.has_app else Decimal("0.00")
    volume_bonus = _volume_discount(amount)
    return money(tier_discount(customer, amount) + app_bonus + volume_bonus)


def _volume_discount(amount: Decimal) -> Decimal:
    if amount > Decimal("1000.00"):
        return Decimal("80.00")
    if amount > Decimal("500.00"):
        return Decimal("35.00")
    if amount > Decimal("100.00"):
        return Decimal("10.00")
    return Decimal("0.00")
