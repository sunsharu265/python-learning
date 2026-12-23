"""
database.py - opens a connection to MySQL (database sampleEcomDB).

The password is never typed in code. Set it in the terminal first (PowerShell):
    $env:DB_PASSWORD = "your-mysql-password"
Optional: DB_HOST (localhost), DB_PORT (3306), DB_USER (root)
"""

import os

import mysql.connector

DB_NAME = "sampleEcomDB"


class DBConnection:
    """Use it with "with", so the connection is always closed:

        with DBConnection() as conn:
            cursor = conn.cursor()
    """

    def __enter__(self):                        # start of the "with" block
        self.conn = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=DB_NAME,
        )
        return self.conn

    def __exit__(self, *error_info):            # end of the "with" block, even after an error
        self.conn.close()
