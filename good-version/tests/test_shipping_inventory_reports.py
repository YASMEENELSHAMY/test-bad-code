from decimal import Decimal

import pytest

from shoppulse.inventory import Inventory
from shoppulse.reports import build_csv_report, build_text_report, summarize_orders
from shoppulse.shipping import calculate_shipping, estimate_shipping_days, track_package


def sample_orders():
    return [
        {"total": "100.00", "status": "paid", "items": [{"category": "books", "qty": 2}]},
        {"total": "20.00", "status": "refunded", "items": [{"category": "fashion", "qty": 1}]},
        {"total": "5.00", "status": "cancelled", "items": [{"category": "electronics", "qty": 3}]},
    ]


def test_shipping_costs_and_days():
    assert calculate_shipping("EG", Decimal("0.5")) == Decimal("3")
    assert calculate_shipping("US", Decimal("12"), fragile=True, express=True) == Decimal("124")
    assert calculate_shipping("DE", Decimal("12")) == Decimal("140")
    assert estimate_shipping_days("UK") == 4
    assert estimate_shipping_days("DE") == 14
    assert estimate_shipping_days("EG", express=True) == 1


def test_shipping_rejects_negative_weight():
    with pytest.raises(ValueError):
        calculate_shipping("US", Decimal("-1"))


def test_track_package():
    assert track_package("delivered") == "active"
    assert track_package("in_transit") == "active"
    assert track_package("lost") == "unknown"


def test_inventory_add_remove_reserve_and_load_line():
    inventory = Inventory()
    assert inventory.add_stock("SKU1", 10)
    assert inventory.remove_stock("SKU1", 4)
    assert inventory.reserve_items(({"sku": "SKU1", "qty": 3},)) == ["SKU1"]
    assert inventory.load_inventory_line("SKU2,5,secondary")
    assert inventory.stock["SKU1:main"] == 3
    assert inventory.stock["SKU2:secondary"] == 5


def test_inventory_validation_and_insufficient_stock():
    inventory = Inventory()
    with pytest.raises(ValueError):
        inventory.add_stock("", 1)
    with pytest.raises(ValueError):
        inventory.add_stock("SKU1", -1)
    with pytest.raises(ValueError):
        inventory.load_inventory_line("bad-line")
    assert inventory.remove_stock("SKU1", 1) is False


def test_reports_text_and_csv():
    metrics = summarize_orders(sample_orders())
    assert metrics.paid == 1
    assert metrics.refunded == 1
    assert metrics.cancelled == 1
    assert metrics.categories["electronics"] == 3
    assert "Total: 125.00" in build_text_report(sample_orders())
    assert "Paid,1" in build_csv_report(sample_orders())
