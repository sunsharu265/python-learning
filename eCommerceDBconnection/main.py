"""
main.py
-------
Menu-driven demo of the Product CRUD on the sampleEcomDB database.

Setup (once):
    python -m pip install -r requirements.txt
    Put your MySQL password in the .env file (DB_PASSWORD=...)

Run (from this folder):
    python main.py
"""

from decimal import Decimal

from db_connection import DatabaseError, DBConnection
from product_crud import ProductCRUD

SAMPLE_PRODUCTS = [
    # (product_name, price, stock, category)
    ("Wireless Mouse", 599.00, 50, "Electronics"),
    ("Mechanical Keyboard", 2499.50, 20, "Electronics"),
    ("Cotton T-Shirt", 399, 100, "Clothing"),
    ("Steel Water Bottle", "249.99", 75, "Kitchen"),
    ("Python Programming Book", 899, 15, "Books"),
]


# ---------------------------------------------------------------------- #
# Small input / output helpers
# ---------------------------------------------------------------------- #
def ask(prompt, convert=str, required=True):
    """Keep asking until the user types something `convert` accepts.

    Returns None when the user leaves it blank and required=False.
    """
    while True:
        text = input(prompt).strip()
        if not text:
            if not required:
                return None
            print("  This field is required.")
            continue
        try:
            return convert(text)
        except (ValueError, ArithmeticError):  # Decimal('abc') raises an ArithmeticError
            print(f"  '{text}' is not valid, please try again.")


def print_products(products):
    if not products:
        print("  No products found.")
        return
    print(f"  {'ID':<5}{'Name':<30}{'Category':<15}{'Price':>12}{'Stock':>8}")
    print("  " + "-" * 70)
    for p in products:
        print(
            f"  {p['product_id']:<5}"
            f"{p['product_name'][:29]:<30}"
            f"{(p['category'] or '-')[:14]:<15}"
            f"{p['price']:>12,.2f}"
            f"{p['stock']:>8}"
        )


# ---------------------------------------------------------------------- #
# One function per menu option
# ---------------------------------------------------------------------- #
def add_product(crud):
    name = ask("Product name: ")
    category = ask("Category (optional): ", required=False)
    price = ask("Price: ", Decimal)
    stock = ask("Stock quantity: ", int)
    new_id = crud.add_product(name, price, stock, category)
    print(f"  Product added with ID {new_id}.")


def add_sample_products(crud):
    count = crud.add_products(SAMPLE_PRODUCTS)
    print(f"  {count} sample products added.")


def view_all_products(crud):
    print_products(crud.get_all_products())


def view_product(crud):
    product_id = ask("Product ID: ", int)
    product = crud.get_product(product_id)
    if product is None:
        print(f"  No product with ID {product_id}.")
    else:
        print_products([product])


def search_products(crud):
    keyword = ask("Search name for: ")
    print_products(crud.search_products(keyword))


def update_product(crud):
    product_id = ask("Product ID to update: ", int)
    product = crud.get_product(product_id)
    if product is None:
        print(f"  No product with ID {product_id}.")
        return

    print_products([product])
    print("  Leave a field blank to keep its current value.")
    answers = {
        "product_name": ask("New name: ", required=False),
        "category": ask("New category: ", required=False),
        "price": ask("New price: ", Decimal, required=False),
        "stock": ask("New stock: ", int, required=False),
    }
    changes = {column: value for column, value in answers.items() if value is not None}
    if not changes:
        print("  Nothing changed.")
        return

    if crud.update_product(product_id, **changes):
        print("  Product updated:")
        print_products([crud.get_product(product_id)])
    else:
        print(f"  Product {product_id} no longer exists.")


def delete_product(crud):
    product_id = ask("Product ID to delete: ", int)
    product = crud.get_product(product_id)
    if product is None:
        print(f"  No product with ID {product_id}.")
        return

    print_products([product])
    if ask("Delete this product? (y/n): ").lower() != "y":
        print("  Delete cancelled.")
        return

    if crud.delete_product(product_id):
        print(f"  Product {product_id} deleted.")
    else:
        print(f"  Product {product_id} was already deleted.")


MENU = {
    "1": ("Add a product", add_product),
    "2": ("Add sample products (bulk insert)", add_sample_products),
    "3": ("View all products", view_all_products),
    "4": ("View a product by ID", view_product),
    "5": ("Search products by name", search_products),
    "6": ("Update a product", update_product),
    "7": ("Delete a product", delete_product),
}


def run_menu(crud):
    while True:
        print("\n===== Product Menu =====")
        for key, (label, _) in MENU.items():
            print(f"  {key}. {label}")
        print("  0. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Bye!")
            return
        if choice not in MENU:
            print("  Invalid choice, please pick a number from the menu.")
            continue

        label, action = MENU[choice]
        print(f"\n--- {label} ---")
        # Errors are handled per action, so one mistake doesn't end the program.
        try:
            action(crud)
        except ValueError as e:
            print(f"  Invalid data: {e}")
        except DatabaseError as e:
            print(f"  Database error: {e}")


def main():
    try:
        with DBConnection() as db:
            print(f"Connected to '{db.database}' on {db.host}:{db.port}")
            crud = ProductCRUD(db)
            crud.create_table()
            run_menu(crud)
        print("Connection closed.")
    except DatabaseError as e:
        print(f"Database error: {e}")
    except (KeyboardInterrupt, EOFError):
        print("\nStopped by user. Connection closed.")


if __name__ == "__main__":
    main()
