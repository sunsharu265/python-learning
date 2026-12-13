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
    
    sql="""
    insert into student
    (student_id, student_name, phone, city)
    values(%s, %s, %s, %s)"""

    values=[
        (7, 'anu', '1234567890', 'hosur'),
        (8, 'abi', '9876543210', 'chennai'),
        (9,  'kumar', '1234567890', 'bangalore'),
    ]
    cursor.executemany(sql, values)
    conn.commit()
    print(cursor.rowcount, "records inserted successfully!")
    sql="""
    update student
    set city=%s
    where student_id=%s"""
    values=[
        ('hosur', 8),
    ]    
    cursor.executemany(sql, values)
    conn.commit()
    print(cursor.rowcount, "records updated successfully!")
except Error as e:
    print("MySQL Error:", e)

finally:
    if cursor is not None:
        cursor.close() 

    if conn is not None and conn.is_connected():
        conn.close()
        print("Connection closed")
