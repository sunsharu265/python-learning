"""
db_connection.py
----------------
A reusable MySQL connection class.

Any CRUD class (Product, Customer, Order, ...) can use this class instead of
writing the connect / cursor / commit / rollback / close code every time.

Usage:
    with DBConnection() as db:
        rows = db.fetch_all("SELECT * FROM products")

Connection settings come from the .env file in this folder, so the password
is never written in the code (this repo is pushed to GitHub, and .env is
listed in .gitignore):

    DB_HOST      default: localhost
    DB_PORT      default: 3306
    DB_USER      default: root
    DB_PASSWORD  default: (empty)
    DB_NAME      default: sampleEcomDB

A variable set in the terminal (for example $env:DB_PASSWORD = "...")
wins over the same name in .env.
"""

import os

import mysql.connector
from dotenv import load_dotenv
from mysql.connector import Error, errorcode
from mysql.connector.constants import ClientFlag

# Read the .env file that sits next to this file, so it is found no matter
# which folder you run the program from.
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))


class DatabaseError(Exception):
    """Raised for any problem talking to MySQL, with a friendly message.

    The original MySQL error number is kept in `.errno`, so callers can
    react to a specific problem if they want to.
    """

    def __init__(self, message, errno=None):
        super().__init__(message)
        self.errno = errno


# Friendly hints for the MySQL errors that come up most often.
FRIENDLY_HINTS = {
    errorcode.ER_ACCESS_DENIED_ERROR: "Access denied - check DB_USER / DB_PASSWORD.",
    errorcode.ER_BAD_DB_ERROR: "Database not found - check DB_NAME "
                               "(names are case-sensitive when MySQL runs on Linux/WSL).",
    errorcode.CR_CONN_HOST_ERROR: "Cannot reach the MySQL server - is it running? "
                                  "Check DB_HOST / DB_PORT.",
    errorcode.ER_NO_SUCH_TABLE: "Table does not exist.",
    errorcode.ER_BAD_FIELD_ERROR: "Unknown column - the table may have different columns.",
    errorcode.ER_DUP_ENTRY: "Duplicate value for a unique column.",
    errorcode.ER_PARSE_ERROR: "SQL syntax error.",
    errorcode.ER_CHECK_CONSTRAINT_VIOLATED: "Value breaks a CHECK rule on the table.",
}


def _friendly(error):
    """Turn a mysql.connector Error into a readable one-line message."""
    hint = FRIENDLY_HINTS.get(error.errno, "MySQL error.")
    return f"{hint} [MySQL {error.errno}: {error.msg}]"


class DBConnection:
    """Opens one MySQL connection and offers small helpers to run queries.

    Every helper:
      * opens a cursor and always closes it (even on errors),
      * commits on success and rolls back on failure (for write queries),
      * turns mysql.connector errors into DatabaseError with a clear message.
    """

    def __init__(self, host=None, port=None, user=None, password=None, database=None):
        self.host = host or os.getenv("DB_HOST", "localhost")
        self.user = user or os.getenv("DB_USER", "root")
        # An empty password is valid, so only fall back when None was passed.
        self.password = password if password is not None else os.getenv("DB_PASSWORD", "")
        self.database = database or os.getenv("DB_NAME", "sampleEcomDB")

        raw_port = port or os.getenv("DB_PORT", "3306")
        try:
            self.port = int(raw_port)
        except ValueError:
            raise DatabaseError(f"DB_PORT must be a number, got {raw_port!r}") from None

        self.conn = None

    # ------------------------------------------------------------------ #
    # Opening and closing
    # ------------------------------------------------------------------ #
    def connect(self):
        """Open the connection (does nothing if it is already open)."""
        if self.is_connected():
            return self.conn

        try:
            self.conn = mysql.connector.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                database=self.database,
                autocommit=False,          # we commit / rollback ourselves
                connection_timeout=5,      # fail fast if the server is down
                # Make UPDATE report rows *matched* instead of rows *changed*.
                # Without this, saving a product with the same values returns
                # 0 rows and would look like "product not found".
                client_flags=[ClientFlag.FOUND_ROWS],
            )
        except Error as e:
            self.conn = None
            raise DatabaseError(
                f"Could not connect to '{self.database}' on {self.host}:{self.port}. "
                + _friendly(e),
                e.errno,
            ) from e

        return self.conn

    def is_connected(self):
        """True if the connection is open and the server still answers."""
        if self.conn is None:
            return False
        try:
            return self.conn.is_connected()
        except Error:
            return False

    def close(self):
        """Close the connection. Safe to call more than once."""
        if self.conn is None:
            return
        try:
            if self.conn.is_connected():
                self.conn.close()
        except Error:
            pass  # closing an already-broken connection can fail; nothing to do
        finally:
            self.conn = None

    def commit(self):
        self._require_connection()
        try:
            self.conn.commit()
        except Error as e:
            raise DatabaseError(_friendly(e), e.errno) from e

    def rollback(self):
        """Undo uncommitted changes. Never raises: it is used inside error handling."""
        if self.conn is None:
            return
        try:
            self.conn.rollback()
        except Error:
            pass

    # `with DBConnection() as db:` connects on entry and always closes on exit.
    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is not None:
            self.rollback()
        self.close()
        return False  # never hide the exception from the caller

    # ------------------------------------------------------------------ #
    # Query helpers
    # ------------------------------------------------------------------ #
    def _require_connection(self):
        if not self.is_connected():
            raise DatabaseError(
                "Not connected to the database. "
                "Call connect() first or use 'with DBConnection() as db:'."
            )

    def execute(self, sql, params=None):
        """Run one INSERT / UPDATE / DELETE / CREATE query and commit it.

        Returns (rows_affected, last_insert_id).
        On any error the change is rolled back and DatabaseError is raised.
        """
        self._require_connection()
        cursor = None
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql, params)
            self.conn.commit()
            return cursor.rowcount, cursor.lastrowid
        except Error as e:
            self.rollback()
            raise DatabaseError(_friendly(e), e.errno) from e
        finally:
            if cursor is not None:
                cursor.close()

    def execute_many(self, sql, rows):
        """Run the same query for many rows in one transaction.

        Either every row is saved or none are. Returns rows_affected.
        """
        self._require_connection()
        cursor = None
        try:
            cursor = self.conn.cursor()
            cursor.executemany(sql, rows)
            self.conn.commit()
            return cursor.rowcount
        except Error as e:
            self.rollback()
            raise DatabaseError(_friendly(e), e.errno) from e
        finally:
            if cursor is not None:
                cursor.close()

    def fetch_one(self, sql, params=None):
        """Run a SELECT and return the first row as a dict, or None."""
        self._require_connection()
        cursor = None
        try:
            # buffered=True reads all rows at once, so closing the cursor
            # never fails with "Unread result found".
            cursor = self.conn.cursor(dictionary=True, buffered=True)
            cursor.execute(sql, params)
            return cursor.fetchone()
        except Error as e:
            raise DatabaseError(_friendly(e), e.errno) from e
        finally:
            if cursor is not None:
                cursor.close()

    def fetch_all(self, sql, params=None):
        """Run a SELECT and return every row as a list of dicts."""
        self._require_connection()
        cursor = None
        try:
            cursor = self.conn.cursor(dictionary=True)
            cursor.execute(sql, params)
            return cursor.fetchall()
        except Error as e:
            raise DatabaseError(_friendly(e), e.errno) from e
        finally:
            if cursor is not None:
                cursor.close()
