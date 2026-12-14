"""
main.py
-------
Menu program to Add, View, Update and Delete products.

How to run (from this folder):
    python main.py
"""

from db_connection import DBConnection
from product_crud import ProductCRUD

# Sample data for menu option 2 -> (name, category, price, stock)
sample_products = [
    ("Wireless Mouse", "Electronics", 599.00, 50),
    ("Mechanical Keyboard", "Electronics", 2499.50, 20),
    ("Cotton T-Shirt", "Clothing", 399.00, 100),
    ("Steel Water Bottle", "Kitchen", 249.99, 75),
    ("Python Programming Book", "Books", 899.00, 15),
]

# Step 1: connect to the database
db = DBConnection()
conn = db.connect()

if conn is None:
    print("Program stopped because we could not connect to the database.")
else:
    # Step 2: create the CRUD object and make sure the table exists
    product = ProductCRUD(conn)
    product.create_table()

    # Step 3: show the menu again and again until the user chooses 0
    try:
        while True:
            print()
            print("===== Product Menu =====")
            print("1. Add a product")
            print("2. Add sample products")
            print("3. View all products")
            print("4. View a product by ID")
            print("5. Search products by name")
            print("6. Update price and stock")
            print("7. Delete a product")
            print("0. Exit")
            choice = input("Enter your choice: ")

            if choice == "1":
                try:
                    name = input("Enter product name: ")
                    category = input("Enter category: ")
                    price = float(input("Enter price: "))
                    stock = int(input("Enter stock quantity: "))
                    product.add_product(name, category, price, stock)
                except ValueError:
                    print("Invalid input! Price must be a number and stock must be a whole number.")

            elif choice == "2":
                product.add_many_products(sample_products)

            elif choice == "3":
                product.view_all_products()

            elif choice == "4":
                try:
                    product_id = int(input("Enter product ID: "))
                    product.view_product_by_id(product_id)
                except ValueError:
                    print("Invalid input! Product ID must be a whole number.")

            elif choice == "5":
                keyword = input("Enter product name to search: ")
                product.search_products(keyword)

            elif choice == "6":
                try:
                    product_id = int(input("Enter product ID to update: "))
                    new_price = float(input("Enter new price: "))
                    new_stock = int(input("Enter new stock quantity: "))
                    product.update_product(product_id, new_price, new_stock)
                except ValueError:
                    print("Invalid input! ID and stock must be whole numbers, price must be a number.")

            elif choice == "7":
                try:
                    product_id = int(input("Enter product ID to delete: "))
                    confirm = input("Are you sure? (y/n): ")
                    if confirm.lower() == "y":
                        product.delete_product(product_id)
                    else:
                        print("Delete cancelled.")
                except ValueError:
                    print("Invalid input! Product ID must be a whole number.")

            elif choice == "0":
                print("Thank you, bye!")
                break

            else:
                print("Invalid choice! Please enter a number from 0 to 7.")

    except (KeyboardInterrupt, EOFError):
        # Ctrl+C (or Ctrl+Z on Windows) stops the program safely
        print("\nProgram stopped by user.")

    finally:
        # Step 4: always close the connection, even if there was an error
        db.close()
