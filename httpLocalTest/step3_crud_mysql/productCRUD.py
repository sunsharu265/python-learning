"""
productCRUD.py - Create, Read, Update, Delete on the existing products table.

Same five names as the functions in step 2. Each returns the product as a
dict, or None if there is no product with that id.

Table: sampleEcomDB.products
    product_id, product_name, category, price, stock, created_at, updated_at
created_at and updated_at are filled in by MySQL, so we never send them.
"""

from database import DBConnection

# Only these columns are read: created_at/updated_at are dates, which JSON cannot send.
COLUMNS = "product_id, product_name, category, price, stock"


def to_plain(product):
    """MySQL gives DECIMAL as Decimal("45.00"), which JSON cannot send. Make it 45.0."""
    if product is not None:
        product["price"] = float(product["price"])
    return product


class ProductCRUD:

    def read_all(self):
        with DBConnection() as conn:
            cursor = conn.cursor(dictionary=True)          # rows as dicts, not tuples
            cursor.execute(f"SELECT {COLUMNS} FROM products ORDER BY product_id")
            return [to_plain(row) for row in cursor.fetchall()]

    def read_one(self, product_id):
        with DBConnection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(f"SELECT {COLUMNS} FROM products WHERE product_id = %s", (product_id,))
            return to_plain(cursor.fetchone())             # None when there is no row

    def create(self, data):
        with DBConnection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO products (product_name, category, price, stock) VALUES (%s, %s, %s, %s)",
                (data["product_name"], data["category"], data["price"], data["stock"]),
            )
            conn.commit()
            new_id = cursor.lastrowid                      # the id MySQL gave the new row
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
