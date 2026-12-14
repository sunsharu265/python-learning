"""
LEARNING SHOP - database connection
===================================

Every Python file in learning/shop_project/ connects to MySQL through this
file, so the whole project talks to ONE database: learning_shop.

WHY THE DATABASE NAME IS FIXED
------------------------------
It is written below as DATABASE = "learning_shop", and this file never reads
the DB_NAME environment variable. So changing DB_NAME for your
eCommerceDBconnection/ project (sampleEcomDB) can never point this project
at your other databases, and nothing here can change your old tables.

The LOGIN is the same MySQL server you already use, read from environment
variables (defaults in brackets):
    DB_HOST (localhost)   DB_PORT (3306)   DB_USER (root)   DB_PASSWORD (empty)

CHECK YOUR SETUP (PowerShell, from the repo root)
-------------------------------------------------
    pip install mysql-connector-python
    $env:DB_PASSWORD = "your_password"      # skip if your password is empty
    python learning/shop_project/db.py

USE IT IN YOUR OWN FILES (inside learning/shop_project/)
--------------------------------------------------------
    from db import get_connection

    with get_connection() as conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM products WHERE price < %s", (500,))
        for row in cursor.fetchall():
            print(row["product_name"], row["price"])
        cursor.close()

    After INSERT / UPDATE / DELETE, call conn.commit() - or your change is lost.
"""

import os
from contextlib import contextmanager

try:
    import mysql.connector
    from mysql.connector import errorcode
except ImportError:          # the check below explains how to install it
    mysql = None

DATABASE = "learning_shop"   # fixed on purpose - see the note at the top
TABLES = ("products", "customers", "orders", "order_items")


def login_settings():
    """The MySQL login (no database name) read from environment variables."""
    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER", "root"),
        "password": os.getenv("DB_PASSWORD", ""),
    }


@contextmanager
def get_connection():
    """Open a connection to learning_shop and always close it afterwards."""
    if mysql is None:
        raise RuntimeError("mysql-connector is not installed. Run: pip install mysql-connector-python")
    conn = mysql.connector.connect(**login_settings(), database=DATABASE)
    try:
        yield conn
    finally:
        conn.close()


def check_setup():
    """Connect, then print how many rows each table has."""
    if mysql is None:
        print("Step 1 missing: pip install mysql-connector-python")
        return
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT VERSION()")
            print(f"Connected to MySQL {cursor.fetchone()[0]}, database {DATABASE}")
            for table in TABLES:
                # Safe to put the name in the SQL: it comes from our own fixed
                # list above, never from what a user typed.
                cursor.execute(f"SELECT COUNT(*) FROM {table}")
                print(f"  {table:<12} {cursor.fetchone()[0]} rows")
            cursor.close()
        print("Setup OK.")
    except mysql.connector.Error as error:
        if error.errno == errorcode.ER_BAD_DB_ERROR:
            print(f"Database {DATABASE} not found. Run learning/shop_project/schema.sql first "
                  "(MySQL Workbench: open it, click the lightning icon).")
        elif error.errno == errorcode.ER_NO_SUCH_TABLE:
            print("A table is missing. Run learning/shop_project/schema.sql again.")
        elif error.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print('MySQL refused the login. In PowerShell: $env:DB_PASSWORD = "your_password"')
        elif error.errno in (errorcode.CR_CONN_HOST_ERROR, errorcode.CR_CONNECTION_ERROR):
            print("Cannot reach MySQL. Is the server running? (XAMPP / Services -> MySQL)")
        else:
            print("MySQL error:", error)


if __name__ == "__main__":
    check_setup()
