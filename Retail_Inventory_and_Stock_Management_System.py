# Retail Inventory and Stock Management System
# Python Programming Project 2 - ERP Prototype

import csv
from pathlib import Path
from decimal import Decimal, InvalidOperation

FILE_PATH = Path(__file__).resolve().parent / "Retail_Inventory_Data.csv"

FIELDS = [
    "Product_ID", "Product_Name", "Category",
    "Unit_Cost", "Stock", "Reorder_Level"
]


def save_inventory():
    temp_path = FILE_PATH.with_suffix(".tmp")
    with temp_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(products)
    temp_path.replace(FILE_PATH)


def load_inventory():
    if FILE_PATH.exists():
        with FILE_PATH.open("r", encoding="utf-8") as file:
            records = list(csv.DictReader(file))

        for product in records:
            product["Unit_Cost"] = Decimal(product["Unit_Cost"])
            product["Stock"] = int(product["Stock"])
            product["Reorder_Level"] = int(product["Reorder_Level"])

        return records

    # Original synthetic retail dataset
    sample = [
        ("P001", "Laptop", "Electronics", "550", 20, 5),
        ("P002", "Keyboard", "Electronics", "25", 45, 10),
        ("P003", "Mouse", "Electronics", "15", 60, 10),
        ("P004", "Monitor", "Electronics", "120", 18, 5),
        ("P005", "Headphones", "Electronics", "35", 8, 10),
        ("P006", "Office Chair", "Furniture", "85", 15, 5),
        ("P007", "Desk", "Furniture", "150", 10, 3),
        ("P008", "Bookshelf", "Furniture", "65", 4, 5),
        ("P009", "Notebook", "Stationery", "3", 100, 20),
        ("P010", "Pen Pack", "Stationery", "5", 80, 15),
        ("P011", "Printer Paper", "Stationery", "6", 12, 20),
        ("P012", "Desk Lamp", "Accessories", "20", 25, 5),
        ("P013", "USB Cable", "Accessories", "8", 50, 10),
        ("P014", "Laptop Bag", "Accessories", "30", 7, 10),
        ("P015", "Water Bottle", "Accessories", "12", 35, 10)
    ]

    return [
        dict(zip(FIELDS, (pid, name, category,
                         Decimal(cost), stock, reorder)))
        for pid, name, category, cost, stock, reorder in sample
    ]


def get_integer(prompt, minimum=1):
    try:
        value = int(input(prompt))
        if value >= minimum:
            return value
    except ValueError:
        pass

    print("Invalid quantity.")
    return None


def get_cost():
    try:
        value = Decimal(input("Enter unit cost: "))
        if value.is_finite() and value > 0:
            value = value.quantize(Decimal("0.01"))
            if value > 0:
                return value
    except InvalidOperation:
        pass

    print("Invalid unit cost.")
    return None


def find_product():
    pid = input("Enter Product ID: ").strip().upper()

    for product in products:
        if product["Product_ID"] == pid:
            return product

    print("Product not found.")
    return None


def display_product(product):
    print(
        f'{product["Product_ID"]} | '
        f'{product["Product_Name"]} | '
        f'{product["Category"]} | '
        f'Cost: £{product["Unit_Cost"]:,.2f} | '
        f'Stock: {product["Stock"]} | '
        f'Reorder: {product["Reorder_Level"]}'
    )


def add_product():
    pid = input("New Product ID: ").strip().upper()

    if not pid or any(p["Product_ID"] == pid for p in products):
        print("Invalid or duplicate Product ID.")
        return

    name = input("Product name: ").strip()
    category = input("Category: ").strip()

    if not name or not category:
        print("Name and category are required.")
        return

    cost = get_cost()
    if cost is None:
        return

    stock = get_integer("Opening stock: ", 0)
    if stock is None:
        return

    reorder = get_integer("Reorder level: ", 0)
    if reorder is None:
        return

    products.append({
        "Product_ID": pid,
        "Product_Name": name,
        "Category": category,
        "Unit_Cost": cost,
        "Stock": stock,
        "Reorder_Level": reorder
    })

    save_inventory()
    print("Product added and saved successfully.")


def replenish_stock():
    product = find_product()
    if product is None:
        return

    quantity = get_integer("Quantity received: ")
    if quantity is None:
        return

    product["Stock"] += quantity
    save_inventory()

    print("Stock replenished successfully.")
    print("Updated stock:", product["Stock"])


def process_sale():
    product = find_product()
    if product is None:
        return

    quantity = get_integer("Quantity sold: ")
    if quantity is None:
        return

    if quantity > product["Stock"]:
        print("Insufficient stock. Sale rejected.")
        return

    product["Stock"] -= quantity
    save_inventory()

    print("Sale processed successfully.")
    print("Remaining stock:", product["Stock"])

    if product["Stock"] <= product["Reorder_Level"]:
        print("WARNING: Product requires replenishment.")


def low_stock_report():
    print("\nLOW STOCK REPORT")
    print("=" * 55)

    low_stock = [
        p for p in products
        if p["Stock"] <= p["Reorder_Level"]
    ]

    for product in low_stock:
        display_product(product)

    print("Products requiring replenishment:", len(low_stock))


def inventory_summary():
    total_units = sum(p["Stock"] for p in products)

    total_value = sum(
        p["Stock"] * p["Unit_Cost"] for p in products
    )

    print("\nINVENTORY SUMMARY")
    print("=" * 55)
    print("Total products:", len(products))
    print("Total stock units:", total_units)
    print(f"Total inventory value: £{total_value:,.2f}")

    print("\nINVENTORY VALUE BY CATEGORY")

    categories = sorted({p["Category"] for p in products})

    for category in categories:
        value = sum(
            p["Stock"] * p["Unit_Cost"]
            for p in products
            if p["Category"] == category
        )
        print(f"{category}: £{value:,.2f}")


# Initialise inventory and save the dataset
products = load_inventory()
save_inventory()

print("RETAIL INVENTORY AND STOCK MANAGEMENT SYSTEM")
print("=" * 55)
print("Inventory dataset:", FILE_PATH)

# Interactive ERP menu
while True:
    print("\nINVENTORY MANAGEMENT MENU")
    print("1. View all products")
    print("2. Search product by ID")
    print("3. Add new product")
    print("4. Replenish stock")
    print("5. Process sale")
    print("6. Low stock report")
    print("7. Inventory summary")
    print("8. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        for product in products:
            display_product(product)

    elif choice == "2":
        product = find_product()
        if product is not None:
            display_product(product)

    elif choice == "3":
        add_product()

    elif choice == "4":
        replenish_stock()

    elif choice == "5":
        process_sale()

    elif choice == "6":
        low_stock_report()

    elif choice == "7":
        inventory_summary()

    elif choice == "8":
        print("Thank you. System closed.")
        break

    else:
        print("Invalid choice. Please try again.")