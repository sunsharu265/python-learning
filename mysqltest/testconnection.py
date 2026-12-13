import mysql.connector
from mysql.connector import Error
conn = None
cursor = None

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password='',
        database="sharucollege",
        port=3306    
    )

    if conn.is_connected():
        print("succesfully connected to mysqul database!")
        
        cursor = conn.cursor()
        print("cursor created successfully!")

except Error as e:
    print(f"error connecting to mysql:{e}")

finally:
    if conn is not None:
        cursor.close()
    if conn is not None and conn.is_connected():
        conn.close()
        print("mysql connection is closed!")

);