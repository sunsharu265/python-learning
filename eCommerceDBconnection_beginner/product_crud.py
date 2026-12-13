"""
product_crud.py
---------------
CRUD = Create, Read, Update, Delete.
All the MySQL queries for the "product" table are inside this class.

REAL LIFE IDEA
--------------
Think about a shopkeeper and the STOCK REGISTER book in a shop.

    Write a new item in the register        ->  CREATE  ->  INSERT
    Look up an item in the register         ->  READ    ->  SELECT
    Correct the price or quantity           ->  UPDATE  ->  UPDATE
    Strike out an item we stopped selling   ->  DELETE  ->  DELETE

    commit()    ->  writing the change in pen (it is saved)
    rollback()  ->  tearing up the rough draft (nothing is saved)

Every method follows the same pattern:
    try     -> run the query (and commit if we changed data)
    except  -> print the error (and rollback if we changed data)
    finally -> always close the cursor
"""

from mysql.connector import Error


class ProductCRUD:

    def __init__(self, conn):
        # conn is the connection we get from DBConnection().connect()
        self.conn = conn

    # ------------------------------------------------------------
    # Create the product table (only if it does not exist yet)
    # ------------------------------------------------------------
    def create_table(self):
        cursor = None
        try:
            cursor = self.conn.cursor()
            sql = """
            CREATE TABLE IF NOT EXISTS product (
                product_id    INT AUTO_INCREMENT PRIMARY KEY,
                product_name  VARCHAR(100)   NOT NULL,
                category      VARCHAR(50),
                price         DECIMAL(10, 2) NOT NULL CHECK (price >= 0),
                stock         INT            NOT NULL DEFAULT 0 CHECK (stock >= 0),
                created_at    TIMESTAMP      DEFAULT CURRENT_TIMESTAMP,
                updated_at    TIMESTAMP      DEFAULT CURRENT_TIMESTAMP
                                             ON UPDATE CURRENT_TIMESTAMP
            )"""
            cursor.execute(sql)
            # CREATE TABLE is saved automatically, so no commit() is needed here.
            print("Product table is ready.")
        except Error as e:
            print("Error creating product table:", e)
        finally:
            if cursor is not None:
                cursor.close()

    # ------------------------------------------------------------
    # CREATE - add one product
    # ------------------------------------------------------------
    def add_product(self, name, category, price, stock):
        # First check the values before sending them to MySQL
        if name.strip() == "":
            print("Product name cannot be empty.")
            return
        if price < 0:
            print("Price cannot be negative.")
            return
        if stock < 0:
            print("Stock cannot be negative.")
            return

        cursor = None
        try:
            cursor = self.conn.cursor()
            sql = """
            INSERT INTO product (product_name, category, price, stock)
            VALUES (%s, %s, %s, %s)"""
            values = (name.strip(), category.strip(), price, stock)
            cursor.execute(sql, values)
            self.conn.commit()      # save the change
            print("Product added successfully! New product ID:", cursor.lastrowid)
        except Error as e:
            self.conn.rollback()    # undo the change because something went wrong
            print("Error adding product:", e)
        finally:
            if cursor is not None:
                cursor.close()

    # ------------------------------------------------------------
    # CREATE - add many products at once
    # products = [(name, category, price, stock), ...]
    # ------------------------------------------------------------
    def add_many_products(self, products):
        cursor = None
        try:
            cursor = self.conn.cursor()
            sql = """
            INSERT INTO product (product_name, category, price, stock)
            VALUES (%s, %s, %s, %s)"""
            cursor.executemany(sql, products)
            self.conn.commit()
            print(cursor.rowcount, "products added successfully!")
        except Error as e:
            self.conn.rollback()    # none of the products are saved
            print("Error adding products:", e)
        finally:
            if cursor is not None:
                cursor.close()

    # ------------------------------------------------------------
    # READ - show all products
    # ------------------------------------------------------------
    def view_all_products(self):
        cursor = None
        try:
            cursor = self.conn.cursor()
            sql = "SELECT product_id, product_name, category, price, stock FROM product"
            cursor.execute(sql)
            rows = cursor.fetchall()     # list of tuples

            if len(rows) == 0:
                print("No products found.")
            else:
                self.print_products(rows)
        except Error as e:
            print("Error reading products:", e)
        finally:
            if cursor is not None:
                cursor.close()

    # ------------------------------------------------------------
    # READ - show one product by its ID
    # ------------------------------------------------------------
    def view_product_by_id(self, product_id):
        cursor = None
        try:
            cursor = self.conn.cursor()
            sql = """
            SELECT product_id, product_name, category, price, stock
            FROM product
            WHERE product_id = %s"""
            cursor.execute(sql, (product_id,))   # the comma makes it a tuple
            row = cursor.fetchone()              # one tuple, or None

            if row is None:
                print("No product found with ID", product_id)
            else:
                self.print_products([row])
        except Error as e:
            print("Error reading product:", e)
        finally:
            if cursor is not None:
                cursor.close()

    # ------------------------------------------------------------
    # READ - search products by name
    # ------------------------------------------------------------
    def search_products(self, keyword):
        cursor = None
        try:
            cursor = self.conn.cursor()
            sql = """
            SELECT product_id, product_name, category, price, stock
            FROM product
            WHERE product_name LIKE %s"""
            # % means "anything", so %mouse% finds names that contain "mouse"
            cursor.execute(sql, ("%" + keyword + "%",))
            rows = cursor.fetchall()

            if len(rows) == 0:
                print("No products found matching", keyword)
            else:
                self.print_products(rows)
        except Error as e:
            print("Error searching products:", e)
        finally:
            if cursor is not None:
                cursor.close()

    # ------------------------------------------------------------
    # UPDATE - change the price and stock of a product
    # ------------------------------------------------------------
    def update_product(self, product_id, new_price, new_stock):
        if new_price < 0:
            print("Price cannot be negative.")
            return
        if new_stock < 0:
            print("Stock cannot be negative.")
            return

        cursor = None
        try:
            cursor = self.conn.cursor()
            sql = """
            UPDATE product
            SET price = %s, stock = %s
            WHERE product_id = %s"""
            cursor.execute(sql, (new_price, new_stock, product_id))
            self.conn.commit()

            # rowcount = how many rows MySQL actually changed
            if cursor.rowcount == 0:
                print("Nothing was updated. Either product ID", product_id,
                      "does not exist, or the price and stock are already the same.")
            else:
                print("Product", product_id, "updated successfully!")
        except Error as e:
            self.conn.rollback()
            print("Error updating product:", e)
        finally:
            if cursor is not None:
                cursor.close()

    # ------------------------------------------------------------
    # DELETE - remove a product
    # ------------------------------------------------------------
    def delete_product(self, product_id):
        cursor = None
        try:
            cursor = self.conn.cursor()
            sql = "DELETE FROM product WHERE product_id = %s"
            cursor.execute(sql, (product_id,))
            self.conn.commit()

            if cursor.rowcount == 0:
                print("No product found with ID", product_id)
            else:
                print("Product", product_id, "deleted successfully!")
        except Error as e:
            self.conn.rollback()
            print("Error deleting product:", e)
        finally:
            if cursor is not None:
                cursor.close()

    # ------------------------------------------------------------
    # Helper - print a list of product rows neatly
    # ------------------------------------------------------------
    def print_products(self, rows):
        print("ID | Name | Category | Price | Stock")
        print("-" * 45)
        for row in rows:
            product_id, name, category, price, stock = row   # unpack the tuple
            print(f"{product_id} | {name} | {category} | {price} | {stock}")


# ===============================================================
# PRACTICE ASSIGNMENTS  (add your code to the class above, then a menu option in main.py)
# ===============================================================
# 1. Add a method count_products() that prints how many products are
#    in the table.  Hint: SELECT COUNT(*) FROM product
#
# 2. Add a method view_by_category(category) that shows only the
#    products of one category, for example "Electronics".
#
# 3. Add a method view_low_stock(limit) that shows products whose
#    stock is less than the limit, so the shopkeeper knows what to re-order.
#
# 4. Add a method update_name(product_id, new_name). Do not allow an
#    empty name, and print a message if the product ID does not exist.
#
# 5. Add a method sell_product(product_id, quantity) that reduces the
#    stock when a customer buys something. Do not allow the stock to go
#    below 0 - print "Not enough stock" instead.
#
# 6. THINK AND WRITE (no code): Right now, when price is "nan" MySQL
#    gives the error "Column 'price' cannot be null". Where would you
#    add a check so the user sees a friendlier message instead?
