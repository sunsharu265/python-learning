import mysql.connector
from mysql.connector import Error
conn = None
cursor = None
try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password='',
        database="ktkcompany",
        port=3306    
    )
    if conn.is_connected():
        print("succesfully connected to mysqul database!")
        cursor = conn.cursor()
    #details=[]
    #n=int(input("enter the number of records you want to insert:"))
    #for i in range(n):
        #employeeid=int(input("enter employee id>5:"))
        #firstname=input("enter first name:")
        #lastname=input("enter last name:")
        #emailid=input("enter email id:")
        #salary=int(input("enter salary:"))
        #joindate=input("enter join date:")
        #department=input("enter department:")
        #details.append((employeeid, firstname, lastname, emailid, salary, joindate, department))
    #sql=""" insert into employee (employeeid, firstname, lastname, emailid, salary, joindate, department)
    #values(%s, %s, %s, %s, %s, %s, %s)"""
    #cursor.executemany(sql, details)
    #conn.commit()
    #print(cursor.rowcount, "records inserted successfully!")
    #alter_sql =  """
    #alter table employee
    #add column department varchar(50)"""
    #cursor.execute(alter_sql)
    #conn.commit()
    #print("column added successfully!")
    update_sql = """
    update employee
    set department = %s
    where employeeid = %s"""
    update_values = [
        ("IT", 1),
        ("HR", 2),
        ("Finance", 3),
        ("Sales", 4),
        ("Data Management", 5),
        ("Manager", 6)
    ]
    for department, employeeid in update_values:
        cursor.execute(update_sql, (department, employeeid))
    conn.commit()
    print("record updated successfully!")
except Error as e:  
    print("MySQL Error:", e)
finally:
    if cursor is not None:
        cursor.close() 
    if conn is not None and conn.is_connected():
        conn.close()
        print("Connection closed")