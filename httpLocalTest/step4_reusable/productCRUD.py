"""
productCRUD.py - CRUD for the existing sampleEcomDB.products table.

TO ADD A NEW CRUD (orders, users, ...): copy this file to orderCRUD.py,
change FIELDS, COLUMNS, the SQL and the class name, then add ONE line to
RESOURCES in server.py. Keep these 6 method names, because server.py calls them:

    validate(data)      error message, or None if the data is fine
    read_all()          list of every row
    read_one(id)        one row as a dict, or None if not found
    create(data)        add a row, return it
    update(id, data)    replace a row, return it, or None if not found
    delete(id)          remove a row, return it, or None if not found
"""

from database import DBConnection
from validation import check_fields

# Only these columns are read: created_at/updated_at are dates, which JSON cannot send.
COLUMNS = "product_id, product_name, category, price, stock"


def to_plain(product):
    """MySQL gives DECIMAL as Decimal("45.00"), which JSON cannot send. Make it 45.0."""
    if product is not None:
        product["price"] = float(product["price"])
    return product


class ProductCRUD:

    FIELDS = {"product_name": str, "category": str, "price": float, "stock": int}

    def validate(self, data):
        return check_fields(data, self.FIELDS)

    def read_all(self):
        with DBConnection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(f"SELECT {COLUMNS} FROM products ORDER BY product_id")
            return [to_plain(row) for row in cursor.fetchall()]

    def read_one(self, product_id):
        with DBConnection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(f"SELECT {COLUMNS} FROM products WHERE product_id = %s", (product_id,))
            return to_plain(cursor.fetchone())

    def create(self, data):
        with DBConnection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO products (product_name, category, price, stock) VALUES (%s, %s, %s, %s)",
                (data["product_name"], data["category"], data["price"], data["stock"]),
            )
            conn.commit()
            new_id = cursor.lastrowid
        return self.read_one(new_id)

    def update(self, product_id, data):
        if self.read_one(product_id) is None:
            return None
        with DBConnection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE products SET product_name = %s, category = %s, price = %s, stock = %s "
                "WHERE product_id = %s",
                (data["product_name"], data["category"], data["price"], data["stock"], product_id),
            )
            conn.commit()
        return self.read_one(product_id)

    def delete(self, product_id):
        product = self.read_one(product_id)
        if product is None:
            return None
        with DBConnection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM products WHERE product_id = %s", (product_id,))
            conn.commit()
        return product
