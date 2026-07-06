from collections import defaultdict
from dataclasses import dataclass, field


@dataclass
class Inventory:
    stock: dict[str, int] = field(default_factory=lambda: defaultdict(int))

    def add_stock(self, sku: str, quantity: int, warehouse: str = "main") -> bool:
        self._validate_sku(sku)
        self._validate_quantity(quantity)
        self.stock[self._key(sku, warehouse)] += quantity
        return True

    def remove_stock(self, sku: str, quantity: int, warehouse: str = "main") -> bool:
        self._validate_sku(sku)
        self._validate_quantity(quantity)
        key = self._key(sku, warehouse)
        if self.stock[key] < quantity:
            return False
        self.stock[key] -= quantity
        return True

    def reserve_items(self, items: tuple[dict[str, int | str], ...]) -> list[str]:
        reserved = []
        for item in items:
            sku = str(item["sku"])
            quantity = int(item["qty"])
            if self.remove_stock(sku, quantity):
                reserved.append(sku)
        return reserved

    def load_inventory_line(self, line: str) -> bool:
        sku, quantity, warehouse = self._parse_inventory_line(line)
        return self.add_stock(sku, quantity, warehouse)

    @staticmethod
    def _parse_inventory_line(line: str) -> tuple[str, int, str]:
        parts = [part.strip() for part in line.split(",")]
        if len(parts) != 3:
            raise ValueError("inventory line must have sku, quantity, warehouse")
        return parts[0], int(parts[1]), parts[2]

    @staticmethod
    def _validate_sku(sku: str) -> None:
        if not sku:
            raise ValueError("sku is required")

    @staticmethod
    def _validate_quantity(quantity: int) -> None:
        if quantity < 0:
            raise ValueError("quantity cannot be negative")

    @staticmethod
    def _key(sku: str, warehouse: str) -> str:
        return f"{sku}:{warehouse}"
