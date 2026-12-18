"""Helper functions for the retail billing system."""

GST_RATE = 0.18


def tiered_discount_rate(subtotal):
    """Return discount rate based on subtotal."""
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def calculate_gst(amount, rate=GST_RATE):
    return amount * rate


def line_total(price, qty):
    return price * qty


def format_line(name, qty, price):
    return f"{name:<20}{qty:>5}{price:>10.2f}{line_total(price, qty):>12.2f}"
