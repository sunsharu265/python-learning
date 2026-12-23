from mysql.connector import Error

class userCrud:
    def __init__(self, conn):
        self.conn = conn

    def create_table(self):
        cursor = None
        try:
            cursor= self.conn .cursor()
            sql= """
                create table if not exists user(
                    employeeId int auto_increment  primary key not null,
                    name varchar(50) not null,
                    emailid varchar (50) not null,
                    phone varchar (15)not null,
                    location varchar(50)not null,
                    created_at timestamp default current_timestamp not null 
                )"""
            cursor.execute(sql)
            self.conn.commit()
            print("user table is ready")
        except Error as e:
            print("error creating user table: ",e)
        finally:
            if cursor is not None:
                cursor.close()    

    def insert_user(self, name,emailid,phone,location):
        cursor=None
        try:
            validatedName = self.validateName(name)
            validatedEmail = self.validateEmail(emailid)
            validatedPhone = self.validatePhone(phone)
            validatedLocation = self.validateLocation(location)
            
            if not all([validatedName, validatedEmail, validatedPhone, validatedLocation]):
                print("User insertion aborted due to validation errors.")
                return
            
            cursor =self.conn.cursor()
            sql=""" 
            insert into user(name,emailid,phone,location)
            values (%s,%s,%s,%s)
            """
            values = (validatedName, validatedEmail, validatedPhone, validatedLocation)
            cursor.execute(sql,values)  
            self.conn.commit() 
            print("user inserted sucessfully") 
        except Error as e:
            self.conn.rollback()
            print("error inserting user table: ",e)
        finally:
            if cursor is not None:
                cursor.close()

    def show_all_user(self):
        cursor=None
        try:
            cursor= self.conn.cursor()
            sql="select employeeId,name,emailid,phone,location from user"
            cursor.execute(sql)
            rows =cursor.fetchall()
            
            if rows:
                print("User records retrieved successfully!")
                for user in rows:
                    print(user)
            else:
                print( "no users found")       
        except Error as e:
            print ("error on user table:" ,e)
        finally:
            if cursor is not  None:
                cursor.close()                    
    def update_user(self):
        cursor= None
        try:
            cursor= self.conn.cursor()
            sql=""" update user
                set name=%s,
                location=%s
                where employeeid=%s"""
            values = [
                ("sharu","banglore",2),
                ("divya", "chennai", 3) 
                ]
            cursor.executemany(sql,values)
            self.conn.commit()
            print("user updated sucessfully")
        except Error as e:
            print("error on update table:",e )
        finally:    
            if cursor is not None:
                cursor.close()
    def delete_user(self):
        cursor = None
        try:
            cursor=self.conn.cursor()
            sql="""delete from user
            where employeeId=%s"""
            values=(1,)
            cursor.execute(sql,values)
            self.conn.commit()
            print("user firstrow deleted succesfully")
        except Error as e:
            print("error on delete table:",e)
        finally:
            if cursor is not None:
                cursor.close()   

    def validateName(self, name):
        cleaned_name= name.strip()
        if cleaned_name.isalpha():
            return cleaned_name
        else:
            print("Invalid name! Name should only contain alphabetic characters.")
            return None

    def validateEmail(self, email):
        cleaned_email= email.strip()
        if "@" in cleaned_email and "." in cleaned_email:
            return cleaned_email
        else:
            print("Invalid email! Email should contain '@' and '.' characters.")
            return None

    def validatePhone(self, phone):
        cleaned_phone= str(phone).strip()
        if cleaned_phone.isdigit() and len(cleaned_phone) == 10:
            return cleaned_phone
        else:
            print("Invalid phone number! Phone number should be a 10-digit number.")
            return None

    def validateLocation(self, location):
        cleaned_location= location.strip()
        if cleaned_location:
            return cleaned_location
        else:
            print("Invalid location! Location cannot be empty.")
            return None