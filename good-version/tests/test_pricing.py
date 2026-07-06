from decimal import Decimal

import pytest

from shoppulse.pricing import Customer, Item, Order, calculate_invoice, customer_discount, format_currency, refund_amount, subtotal


def test_item_line_total_and_subtotal():
    items = (Item("A", Decimal("10.00"), 2), Item("B", Decimal("5.50"), 1))
    assert subtotal(items) == Decimal("25.50")


def test_negative_item_values_are_rejected():
    with pytest.raises(ValueError):
        Item("A", Decimal("1.00"), -1).line_total()
    with pytest.raises(ValueError):
        Item("A", Decimal("-1.00"), 1).line_total()


def test_calculate_invoice_with_tier_coupon_age_and_tax():
    customer = Customer("C1", tier="gold", age=70)
    order = Order(customer, (Item("A", Decimal("100.00"), 2),))
    assert calculate_invoice(order, ("SAVE10",)) == Decimal("159.60")


def test_calculate_invoice_never_goes_below_zero():
    customer = Customer("C1", tier="gold", age=70)
    order = Order(customer, (Item("A", Decimal("1.00"), 1),))
    assert calculate_invoice(order, ("SAVE10", "VIP")) == Decimal("0.00")


def test_refund_amount_rates():
    order = Order(Customer("C1"), (Item("A", Decimal("100.00"), 1),))
    assert refund_amount(order, "late") == Decimal("28.50")
    assert refund_amount(order, "damaged") == Decimal("57.00")
    assert refund_amount(order, "lost") == Decimal("114.00")
    assert refund_amount(order, "other") == Decimal("0.00")


def test_customer_discount_volume_and_app_bonus():
    customer = Customer("C1", tier="silver", has_app=True)
    cart = (Item("A", Decimal("600.00"), 1),)
    assert customer_discount(customer, cart) == Decimal("100.00")


def test_customer_discount_for_small_cart():
    customer = Customer("C1", tier="bronze", has_app=False)
    cart = (Item("A", Decimal("20.00"), 1),)
    assert customer_discount(customer, cart) == Decimal("0.00")


def test_format_currency():
    assert format_currency(Decimal("10.126")) == "$10.13"
