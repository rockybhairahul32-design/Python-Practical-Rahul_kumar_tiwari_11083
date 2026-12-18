# Modular Retail Inventory & Billing System (uses billing_utils.py)
import math
from datetime import datetime
import billing_utils as bu

inventory = {
    "P101": {"name": "Rice 5kg",     "price": 320.0,  "stock": 20, "category": "Grocery"},
    "P102": {"name": "Olive Oil",    "price": 650.0,  "stock": 10, "category": "Grocery"},
    "P201": {"name": "Headphones",   "price": 1499.0, "stock": 5,  "category": "Electronics"},
    "P202": {"name": "USB Cable",    "price": 199.0,  "stock": 40, "category": "Electronics"},
    "P301": {"name": "Notebook",     "price": 60.0,   "stock": 100, "category": "Stationery"},
}
promo_categories = {"Electronics", "Clothing"}
cart = []                    # list of dicts
purchased_categories = set()


def show_inventory():
    print(f"\n{'Code':<8}{'Name':<15}{'Price':>9}{'Stock':>7}  Category")
    for code, item in inventory.items():
        print(f"{code:<8}{item['name']:<15}{item['price']:>9.2f}{item['stock']:>7}  {item['category']}")


def add_to_cart():
    code = input("Product code: ").strip().upper()
    if code not in inventory:
        print("Invalid product code.")
        return
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("Quantity must be a number.")
        return
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"Invalid quantity (available: {inventory[code]['stock']}).")
        return
    inventory[code]["stock"] -= qty
    cart.append({"code": code, "qty": qty})
    purchased_categories.add(inventory[code]["category"])
    print("Added to cart.")


def print_invoice():
    if not cart:
        print("Cart is empty.")
        return
    print("\n" + "=" * 49)
    print("               RETAIL INVOICE")
    print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("=" * 49)
    print(f"{'Item':<20}{'Qty':>5}{'Price':>10}{'Total':>12}")
    subtotal = 0
    for entry in cart:
        it = inventory[entry["code"]]
        print(bu.format_line(it["name"], entry["qty"], it["price"]))
        subtotal += bu.line_total(it["price"], entry["qty"])
    rate = bu.tiered_discount_rate(subtotal)
    discount = subtotal * rate
    taxable = subtotal - discount
    gst = bu.calculate_gst(taxable)
    grand = math.ceil(taxable + gst)
    print("-" * 49)
    print(f"{'Subtotal':<37}{subtotal:>12.2f}")
    print(f"{f'Discount ({rate * 100:.0f}%)':<37}{-discount:>12.2f}")
    print(f"{'GST (18%)':<37}{gst:>12.2f}")
    print(f"{'GRAND TOTAL (rounded up)':<37}{grand:>12.2f}")
    print("-" * 49)
    print("Categories purchased :", ", ".join(sorted(purchased_categories)))
    print("Promo categories hit :", ", ".join(sorted(purchased_categories & promo_categories)) or "None")
    print("Promo not yet bought :", ", ".join(sorted(promo_categories - purchased_categories)) or "None")
    print("Thank you for shopping!")


while True:
    print("\n1. Show inventory  2. Add to cart  3. Checkout  0. Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        show_inventory()
    elif ch == "2":
        add_to_cart()
    elif ch == "3":
        print_invoice()
    elif ch == "0":
        break
    else:
        print("Invalid choice.")
