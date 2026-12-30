"""In-memory order lifecycle and stock reservation for a distributor demo."""
from decimal import Decimal

class Distributor:
    def __init__(self, stock):
        if any(not isinstance(q, int) or isinstance(q, bool) or q < 0 for q in stock.values()):
            raise ValueError("Stock quantities must be nonnegative integers")
        self.stock = dict(stock)
        self.orders = {}

    def place(self, order_id, sku, quantity, unit_price):
        price = Decimal(str(unit_price))
        if order_id in self.orders:
            raise ValueError("Duplicate order ID")
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")
        if not price.is_finite() or price < 0:
            raise ValueError("Price must be finite and nonnegative")
        if self.stock.get(sku, 0) < quantity:
            raise ValueError("Insufficient stock")
        self.stock[sku] -= quantity
        self.orders[order_id] = {"sku": sku, "quantity": quantity, "total": str(price * quantity), "status": "placed"}
        return dict(self.orders[order_id])

    def transition(self, order_id, status):
        order = self.orders[order_id]
        allowed = {"placed": {"confirmed", "cancelled"}, "confirmed": {"dispatched", "cancelled"}, "dispatched": {"delivered"}, "delivered": set(), "cancelled": set()}
        if status not in allowed[order["status"]]:
            raise ValueError("Invalid order transition")
        if status == "cancelled":
            self.stock[order["sku"]] += order["quantity"]
        order["status"] = status
        return dict(order)
