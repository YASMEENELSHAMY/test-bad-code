from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class OrderMetrics:
    total: Decimal
    paid: int
    refunded: int
    cancelled: int
    categories: dict[str, int]


def summarize_orders(orders: list[dict]) -> OrderMetrics:
    categories = {"electronics": 0, "books": 0, "fashion": 0}
    status_counts = {"paid": 0, "refunded": 0, "cancelled": 0}
    total = Decimal("0.00")

    for order in orders:
        total += Decimal(str(order.get("total", 0)))
        status = order.get("status")
        if status in status_counts:
            status_counts[status] += 1
        _add_category_quantities(categories, order.get("items", []))

    return OrderMetrics(
        total=total,
        paid=status_counts["paid"],
        refunded=status_counts["refunded"],
        cancelled=status_counts["cancelled"],
        categories=categories,
    )


def build_text_report(orders: list[dict]) -> str:
    metrics = summarize_orders(orders)
    rows = _metric_rows(metrics, separator=": ")
    return "\n".join(rows)


def build_csv_report(orders: list[dict]) -> str:
    metrics = summarize_orders(orders)
    rows = _metric_rows(metrics, separator=",")
    return "\n".join(rows)


def _add_category_quantities(categories: dict[str, int], items: list[dict]) -> None:
    for item in items:
        category = item.get("category")
        if category in categories:
            categories[category] += int(item.get("qty", 0))


def _metric_rows(metrics: OrderMetrics, separator: str) -> list[str]:
    rows = [
        f"Total{separator}{metrics.total}",
        f"Paid{separator}{metrics.paid}",
        f"Refunded{separator}{metrics.refunded}",
        f"Cancelled{separator}{metrics.cancelled}",
    ]
    rows.extend(f"{category.title()}{separator}{quantity}" for category, quantity in metrics.categories.items())
    return rows
