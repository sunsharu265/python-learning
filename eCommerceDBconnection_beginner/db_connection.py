"""
db_connection.py
----------------
A simple class to connect to MySQL. We write it once and reuse it
in any program that needs the database.

REAL LIFE IDEA
--------------
Think about the key to a shop's store room.
    connect()  ->  unlock the store room once in the morning
    conn       ->  the open door everyone uses during the day
    close()    ->  lock the store room before going home
We don't make a new key for every item we take out - we reuse the same one.

How to use it:
    db = DBConnection()
    conn = db.connect()
    ... run your queries using conn ...
    db.close()
"""

import mysql.connector
from mysql.connector import Error


class DBConnection:

    # The values after "=" are default values.
    # Put your own MySQL password in password="" below.
    # (Do not push your real password to GitHub!)
    def __init__(self, host="localhost", user="root", password="",
                 database="sampleEcomDB", port=3306):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.port = port
        self.conn = None    # no connection yet

    def connect(self):
        """Open the connection. Returns the connection, or None if it failed."""
        try:
            self.conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port
            )
            if self.conn.is_connected():
                print("Successfully connected to", self.database, "database!")
            return self.conn

        except Error as e:
            print("Error while connecting to MySQL:", e)
            print("Check host, user, password and database name in db_connection.py")
            return None

    def close(self):
        """Close the connection if it is open."""
        if self.conn is not None and self.conn.is_connected():
            self.conn.close()
            print("MySQL connection closed.")
