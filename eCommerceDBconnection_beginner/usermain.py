from db_connection import DBConnection
from userCrud import userCrud

db= DBConnection()
conn=db.connect()

if conn is None:
    print("program stopped because we could not connect database.")
else:
    user = userCrud(conn)
    user.create_table()

    actions = {
        '1' : "Insert User",
        '2' : "Show All Users",
        '3' : "Update User",
        '4' : "Delete User",
        '5' : "Exit"
    }

    while True:
        print("\n===== User Menu =====")
        for key, action in actions.items():
            print(f"{key}. {action}")
        choice = input("Enter your choice: ")

        if choice == '1':
            # Get user inputs
            name = input('Enter Your Name: ')
            email = input('Enter Email: ')
            phone = input('Phone: ')
            location = input('Location: ')
            user.insert_user(name, email, phone, location)

        elif choice == '2':
            user.show_all_user()

        elif choice == '3':
            user.update_user()

        elif choice == '4':
            user.delete_user()

        elif choice == '5':
            print("Exiting the program.")
            break

        else:
            print("Invalid choice. Please try again.")
    
    conn.close()