"""
product_crud.py
---------------
CRUD (Create, Read, Update, Delete) for the `products` table using plain
MySQL queries.

This class never opens a connection itself. It receives a DBConnection,
so the same connection class can be reused by other CRUD classes later
(customer_crud.py, order_crud.py, ...).

Two kinds of errors can come out of this class:
    ValueError     -> the data passed in is invalid (checked before MySQL is touched)
    DatabaseError  -> MySQL rejected the query (the change was already rolled back)
"""

from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

from db_connection import DBConnection


class ProductCRUD:
    CREATE_TABLE_SQL = """
        CREATE TABLE IF NOT EXISTS products (
            product_id    INT AUTO_INCREMENT PRIMARY KEY,
            product_name  VARCHAR(100)   NOT NULL,
            category      VARCHAR(50),
            price         DECIMAL(10, 2) NOT NULL CHECK (price >= 0),
            stock         INT            NOT NULL DEFAULT 0 CHECK (stock >= 0),
            created_at    TIMESTAMP      DEFAULT CURRENT_TIMESTAMP,
            updated_at    TIMESTAMP      DEFAULT CURRENT_TIMESTAMP
                                         ON UPDATE CURRENT_TIMESTAMP
        )
    """

    SELECT_COLUMNS = "product_id, product_name, category, price, stock, created_at, updated_at"

    # Column names cannot be sent as %s parameters, so update_product()
    # only accepts names from this list. That keeps it safe from SQL injection.
    UPDATABLE_COLUMNS = ("product_name", "category", "price", "stock")

    MAX_NAME_LENGTH = 100
    MAX_CATEGORY_LENGTH = 50
    MAX_PRICE = Decimal("99999999.99")   # biggest value DECIMAL(10, 2) can hold
    MAX_STOCK = 2_147_483_647            # biggest value an INT column can hold

    def __init__(self, db):
        if not isinstance(db, DBConnection):
            raise TypeError("ProductCRUD needs a DBConnection object")
        self.db = db

    def create_table(self):
        """Create the products table if it does not exist yet."""
        self.db.execute(self.CREATE_TABLE_SQL)

    # ------------------------------------------------------------------ #
    # CREATE
    # ------------------------------------------------------------------ #
    def add_product(self, product_name, price, stock=0, category=None):
        """Insert one product and return its new product_id."""
        values = (
            self._clean_name(product_name),
            self._clean_category(category),
            self._clean_price(price),
            self._clean_stock(stock),
        )
        sql = """
            INSERT INTO products (product_name, category, price, stock)
            VALUES (%s, %s, %s, %s)
        """
        _, new_id = self.db.execute(sql, values)
        return new_id

    def add_products(self, products):
        """Insert many products in one transaction (all or nothing).

        `products` is a list of tuples in the same order as add_product():
            [(product_name, price, stock, category), ...]
        Every row is checked first, so one bad row means nothing is inserted.
        Returns how many rows were inserted.
        """
        if not products:
            raise ValueError("No products given to insert")

        rows = []
        for number, product in enumerate(products, start=1):
            try:
                name, price, stock, category = product
                rows.append((
                    self._clean_name(name),
                    self._clean_category(category),
                    self._clean_price(price),
                    self._clean_stock(stock),
                ))
            except (ValueError, TypeError) as e:
                raise ValueError(f"Product #{number} {product!r} is invalid: {e}") from None

        sql = """
            INSERT INTO products (product_name, category, price, stock)
            VALUES (%s, %s, %s, %s)
        """
        return self.db.execute_many(sql, rows)

    # ------------------------------------------------------------------ #
    # READ
    # ------------------------------------------------------------------ #
    def get_product(self, product_id):
        """Return one product as a dict, or None if it does not exist."""
        sql = f"SELECT {self.SELECT_COLUMNS} FROM products WHERE product_id = %s"
        return self.db.fetch_one(sql, (self._clean_id(product_id),))

    def get_all_products(self):
        """Return every product as a list of dicts (empty list if none)."""
        sql = f"SELECT {self.SELECT_COLUMNS} FROM products ORDER BY product_id"
        return self.db.fetch_all(sql)

    def search_products(self, keyword):
        """Return products whose name contains `keyword` (case-insensitive)."""
        if not isinstance(keyword, str) or not keyword.strip():
            raise ValueError("Search keyword cannot be empty")
        sql = f"""
            SELECT {self.SELECT_COLUMNS} FROM products
            WHERE product_name LIKE %s
            ORDER BY product_name
        """
        return self.db.fetch_all(sql, (f"%{keyword.strip()}%",))

    # ------------------------------------------------------------------ #
    # UPDATE
    # ------------------------------------------------------------------ #
    def update_product(self, product_id, **changes):
        """Update one or more columns of a product.

        Example: crud.update_product(3, price=499.00, stock=20)
        Returns True if the product exists, False if no such product_id.
        """
        product_id = self._clean_id(product_id)
        if not changes:
            raise ValueError("Nothing to update - pass at least one column")

        unknown = [column for column in changes if column not in self.UPDATABLE_COLUMNS]
        if unknown:
            raise ValueError(
                f"Cannot update {unknown}. Allowed columns: {list(self.UPDATABLE_COLUMNS)}"
            )

        cleaners = {
            "product_name": self._clean_name,
            "category": self._clean_category,
            "price": self._clean_price,
            "stock": self._clean_stock,
        }
        set_parts = []
        values = []
        for column, value in changes.items():
            set_parts.append(f"{column} = %s")
            values.append(cleaners[column](value))
        values.append(product_id)

        sql = f"UPDATE products SET {', '.join(set_parts)} WHERE product_id = %s"
        rows_matched, _ = self.db.execute(sql, values)
        return rows_matched > 0

    # ------------------------------------------------------------------ #
    # DELETE
    # ------------------------------------------------------------------ #
    def delete_product(self, product_id):
        """Delete a product. Returns True if deleted, False if it did not exist."""
        sql = "DELETE FROM products WHERE product_id = %s"
        rows_deleted, _ = self.db.execute(sql, (self._clean_id(product_id),))
        return rows_deleted > 0

    # ------------------------------------------------------------------ #
    # Validation helpers - they return a cleaned value or raise ValueError
    # ------------------------------------------------------------------ #
    @staticmethod
    def _clean_id(product_id):
        # bool is a subclass of int in Python, so reject True/False explicitly
        if isinstance(product_id, bool) or not isinstance(product_id, int) or product_id <= 0:
            raise ValueError(f"product_id must be a positive whole number, got {product_id!r}")
        return product_id

    @classmethod
    def _clean_name(cls, product_name):
        if not isinstance(product_name, str) or not product_name.strip():
            raise ValueError("product_name cannot be empty")
        product_name = product_name.strip()
        if len(product_name) > cls.MAX_NAME_LENGTH:
            raise ValueError(f"product_name can be at most {cls.MAX_NAME_LENGTH} characters")
        return product_name

    @classmethod
    def _clean_category(cls, category):
        if category is None:
            return None
        if not isinstance(category, str):
            raise ValueError(f"category must be text, got {category!r}")
        category = category.strip()
        if len(category) > cls.MAX_CATEGORY_LENGTH:
            raise ValueError(f"category can be at most {cls.MAX_CATEGORY_LENGTH} characters")
        return category or None  # store an empty category as NULL

    @classmethod
    def _clean_price(cls, price):
        if isinstance(price, bool):
            raise ValueError(f"price must be a number, got {price!r}")
        try:
            # str() first so a float like 19.99 doesn't become 19.98999999...
            value = Decimal(str(price).strip())
        except (InvalidOperation, ValueError, TypeError):
            raise ValueError(f"price must be a number, got {price!r}") from None
        if not value.is_finite():
            raise ValueError(f"price must be a real number, got {price!r}")
        if value < 0:
            raise ValueError("price cannot be negative")
        if value > cls.MAX_PRICE:
            raise ValueError(f"price cannot be more than {cls.MAX_PRICE}")
        return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    @classmethod
    def _clean_stock(cls, stock):
        if isinstance(stock, bool) or not isinstance(stock, int):
            raise ValueError(f"stock must be a whole number, got {stock!r}")
        if stock < 0:
            raise ValueError("stock cannot be negative")
        if stock > cls.MAX_STOCK:
            raise ValueError(f"stock cannot be more than {cls.MAX_STOCK}")
        return stock
