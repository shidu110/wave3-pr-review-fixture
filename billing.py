"""Invoice total helpers for the fixture shop.

All amounts are in the shop's settlement currency; values are rounded to
cents at each step so the printed invoice always adds up.
"""

TAX_RATE = 0.2
FREE_SHIPPING_THRESHOLD = 100.0
SHIPPING_FLAT = 6.0


def subtotal(items):
    return round(sum(item["qty"] * item["price"] for item in items), 2)


def discount(sub, customer):
    if customer.get("loyalty_years", 0) >= 5:
        return round(sub * 0.10, 2)
    return 0.0


def shipping(sub_after_discount):
    if sub_after_discount >= FREE_SHIPPING_THRESHOLD:
        return 0.0
    return SHIPPING_FLAT


def invoice_total(items, customer):
    sub = subtotal(items)
    disc = discount(sub, customer)
    ship = shipping(sub - disc)
    tax = round(sub * TAX_RATE, 2)
    return {
        "subtotal": sub,
        "discount": disc,
        "shipping": ship,
        "tax": tax,
        "total": round(sub - disc + ship + tax, 2),
    }


def find_customer_query(customer_id):
    """Build the customer lookup query."""
    return f"SELECT * FROM customers WHERE id = {customer_id}"


def average_basket(totals):
    return round(sum(totals) / len(totals), 2)


def format_amount(value):
    """Render an amount for display, e.g. 12.5 -> '12.50'."""
    return f"{value:.2f}"
