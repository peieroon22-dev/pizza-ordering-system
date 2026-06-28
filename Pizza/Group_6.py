import datetime
import os
import sqlite3
import random

# **************************************************************************************
# Program: Group_6.py
# Course: PSP0101 PROBLEM SOLVING AND PROGRAM DESIGN
# Class: TC1V
# Member_1: 1211105942 | HOO XIN YI | 1211105942@student.mmu.edu.my | 0168802509
# Member_2: 1211105538 | OON PEI ER | 1211105538@student.mmu.edu.my | 01136657853
# Member_3: 1211105905 | TAN JING YI | 1211105905@student.mmu.edu.my | 0103671019
# Member_4: 1201103142 | WONG KHAI KING | 1201103142@student.mmu.edu.my | 0122431358
# **************************************************************************************
# Task Distribution
# Member_1:
# Member_2:
# Member_3:
# Member_4:
# **************************************************************************************


# homescreen
def homescreen():
    print('------------------------------------------------------')
    print('|          Welcome To Our Pizza Restaurant!          |')
    print('------------------------------------------------------')
    print("You are: 1 Employee   2 Customer")
    selection = input("Your selection: ")
    if selection == '1':
        menu_employee()
    elif selection == '2':
        menu_customer()
    else:
        print("Invalid selection. Please choose a valid number.Thank you!")
        homescreen()

# login and signup(customer)
def menu_customer():
    print()
    print('====================== Customer ======================')
    print('1 Sign up')
    print('2 Login')
    selection = int(input("Your selection: "))
    if selection == 1:
        customer_signup()
    elif selection == 2:
        customer_login()
    else:
        print("Invalid selection.")
        homescreen()


# create table for customer info
def create_table_customer_with_data():
    conn = sqlite3.connect("pizza.db")

    conn.execute('''
    DROP TABLE IF EXISTS customer;
    ''')

    conn.execute('''
    CREATE TABLE IF NOT EXISTS customer
    (
    customer_id                     TEXT   PRIMARY KEY   NOT NULL,    
    customer_password               TEXT   NOT NULL,
    customer_name                   TEXT,
    customer_phone                  TEXT,
    customer_postcode               TEXT,
    customer_address                TEXT,
    customer_registration_date      TEXT  
    )
    ''')



# login and signup(customer)
def customer_signup():
    print()
    print('------------------------------------------------------')
    print('|                      SIGN UP                      |')
    print('------------------------------------------------------')
    customer_id = input("Enter your User ID: ")
    customer_name = input("Enter your User name: ")
    customer_password = input("Enter your User password: ")
    customer_phone = input("Enter your phone number: ")
    customer_postcode = input('Enter your postcode: ')
    customer_address = input('Enter your address city:')
    now = datetime.datetime.now()
    customer_registration_date = now.strftime('%d/%m/%Y')
    conn = sqlite3.connect("pizza.db")

    conn.execute('''
    INSERT OR IGNORE INTO customer (customer_id, customer_password, customer_name, customer_phone, customer_postcode, customer_address, customer_registration_date)
    VALUES (?, ?, ?, ?, ? ,?, ?)
    ''',
    (customer_id, customer_password, customer_name, customer_phone, customer_postcode, customer_address, customer_registration_date)
    )
    conn.commit()

    conn.close()

    print("Register successful!")
    print()
    customer_login()


def customer_login():
    global login_customer_id
    print()
    print('-----------------------------------------------------')
    print('|                       LOGIN                       |')
    print('-----------------------------------------------------')
    
    login_customer_id = input("Enter your user ID: ")
    customer_password = input("Enter your user password: ")
    is_matched = False
 
    conn = sqlite3.connect("pizza.db")

    cursor = conn.cursor()

    cursor.execute('''
    SELECT customer_id, customer_password FROM customer
    WHERE customer_id = ? AND customer_password = ?;
    ''',
    (login_customer_id, customer_password)
    )

    if ( len(cursor.fetchall()) == 1 ):
        is_matched = True
        print('Login Successfully!')
        customer()
    else:
        print("Login failed, please try again.")
        customer_login()

    conn.close()

    

# service for customer
def customer():
    print()
    print('=================== Customer Menu ===================')
    print('1.View Personal Information   2.Update Personal Information')
    print('3.Order Food                  4.Check Ordered Foods')
    print('5.Logout')
    option = input('Choose: ')
    if option == '1':
        customerview()
    elif option == '2':
        customerupdate()
    elif option == '3':
        available_table()
    elif option == '4':
        vieworder()
    elif option == '5':
        print('Logout Successfully!')
        homescreen()
    else:
        print('Please choose a valid number.Thank you!')
        customer()


# for customer to view their info
def customerview():
    global login_customer_id
    print('------------- View Personal Information -------------')   
    conn = sqlite3.connect("pizza.db")

    cursor = conn.cursor()
    cursor.execute('''
    SELECT customer_id, customer_password, customer_name, customer_phone, customer_postcode, customer_address,
    customer_registration_date FROM customer WHERE customer_id = ?
    ''',
    ([login_customer_id])
    )

    for row in cursor:
        print(f'Customer id:',row[0])
        print(f'Password:',row[1])
        print(f'Customer name:',row[2])
        print(f'Phone:', row[3])
        print(f'Postcode:', row[4])
        print(f'Address:', row[5])
        print(f'Registration date:', row[6])
        customer()
    print


# for customer to update their info
def customerupdate():
    global login_customer_id
    print()
    print('============ Update Personal Information ============')
    print('1. Change your name')
    print('2. Change your phone number')
    print('3. Change your postcode')
    print('4. Change your address')
    print('5. Change your password')
    print('Please select the number of the personal information you want to update.')
    select = input('---->')
    conn = sqlite3.connect("pizza.db")
    cursor = conn.cursor()

    if select == '1':
       user_new_name = input("Enter your name: ")
       cursor.execute('''
       UPDATE customer SET customer_name=? WHERE customer_id=?
       ''',
       (user_new_name, login_customer_id)
        )
       conn.commit()
       conn.close()
       print("Update Successful!")
       customer()
                    
    elif select == '2':
        user_new_phone = input("Enter your phone number: ")
        cursor.execute('''
        UPDATE customer SET customer_phone =? WHERE customer_id=?
        ''',
        (user_new_phone, login_customer_id)
        )
        conn.commit()
        conn.close()
        print("Update Successful!")
        customer()
                    
    elif select == '3':
        user_new_postcode = input("Enter your postcode: ")
        cursor.execute('''
        UPDATE customer SET customer_postcode=? WHERE customer_id=?
        ''',
        (user_new_postcode, login_customer_id)
        )
        conn.commit()
        conn.close()
        print("Update Successful!")
        customer()
                    
    elif select == '4':
        user_new_address = input("Enter your address: ")
        cursor.execute('''
        UPDATE customer SET customer_address =? WHERE customer_id=?
        ''',
        (user_new_address, login_customer_id)
        )
        conn.commit()
        conn.close()
        print("Update Successful!")
        customer()

    elif select == '5':
        user_new_password = input("Enter your password: ")
        cursor.execute('''
        UPDATE customer SET customer_password =? WHERE customer_id=?
        ''',
        (user_new_password, login_customer_id)
        )
        conn.commit()
        conn.close()
        print("Update Successful!")
        customer()

    else:
        print('Invalid number,please try again!')


# for customer to choose table and proceed to order
def available_table():
    global dining_table
    print()
    print("**************** Choose Dining Table ****************")
    print("Please choose an available dining table.")
    print()
    conn = sqlite3.connect("pizza.db")

    cursor = conn.cursor()
    cursor.execute('''
    SELECT table_number, status FROM tables WHERE status="Available"
    ''')

    for row in cursor:
        print(row[0], row[1])
    print()

    dining_table = int(input("Enter table number: "))
    if dining_table in range(1,11):
        cursor.execute('''
        UPDATE tables SET status = 'Occupied' WHERE table_number = ?
        ''',
        ([dining_table])
        )
        conn.commit()
        customer_view_menu()
    else:
        print()
        print('Invalid dining table number. Please reenter the number.Thank you!')
        available_table()
    cursor.close()
    conn.close()

# customer view menu
def customer_view_menu():
    print()
    print("********************* View Menu *********************")
    conn = sqlite3.connect("pizza.db")

    cursor = conn.cursor()
    cursor.execute('''
    SELECT item, price FROM menu
    ''')

    for row in cursor:
        print(row[0], row[1])
    print()

    cursor.close()
    customer_order()
    conn.close()

# order food
def customer_order():
    global current_order, order
    print()
    print("||................... Ordering ...................||")
    conn = sqlite3.connect("pizza.db")
    conn.row_factory = lambda cursor, row: row[0]
    cursor = conn.cursor()
    item = cursor.execute('SELECT item FROM menu').fetchall()

    current_order = []
    while True:
        print("What can I get for you?")
        order = input()
        if order in item:
            current_order.append(order)
        else:
            print("I'm sorry, we don't serve that.")
            continue
    
        print()
        print("1 Add more   2 Nothing else")
        selection = int(input("Your Selection: "))
        print()
        if selection == 1:
            pass
        elif selection == 2:
            break
        else:
            print("Invalid selection, please try again.")
            pass
    print("Thank you for ordering!")
    customer_insert_order()


# create table for customer order
def insert_into_table_order():
    conn = sqlite3.connect("pizza.db")
    
    conn.execute('''
    DROP TABLE IF EXISTS orders;
    ''')

    conn.execute('''
    CREATE TABLE IF NOT EXISTS orders
    (
    order_id        INTEGER       PRIMARY KEY     NOT NULL,
    customer_id     TEXT          NOT NULL,
    item            TEXT          NOT NULL,
    price           INTEGER       NOT NULL,
    order_date      TEXT          NOT NULL,
    table_number    INTEGER       NOT NULL
    )
    ''')


def is_matched_order_id(order_id_par):
    is_matched = False

    conn = sqlite3.connect("pizza.db")

    cursor = conn.cursor()
    cursor.execute('''
    SELECT order_id FROM orders
    WHERE order_id = ?
    ''',
    ([order_id_par])
    )

    if (len(cursor.fetchall()) == 1):
        is_matched = True
    
    conn.close()

    return is_matched

# generate order_id and customer can proceed to view their receipts
def customer_insert_order():
    global order_id
    print()
    print("||------------------ View Order ------------------||")

    for order_id in range(1):
        order_id = (random.randint(1000,1999))

    order_item = '\n'.join(current_order)
    a = datetime.datetime.now()
    order_date = (a.strftime("%x"))
    
    conn = sqlite3.connect("pizza.db")
    conn.row_factory = lambda cursor, row: row[0]
    cursor = conn.cursor()

    cursor.execute('''
    SELECT price FROM menu WHERE item IN ({0})
    '''.format(', '.join('?' for _ in current_order)), 
    current_order)
        
    rows = cursor.fetchall()
    total = sum(rows)

    conn = sqlite3.connect("pizza.db")

    conn.execute('''
    INSERT OR IGNORE INTO orders (order_id, customer_id, item, price, order_date, table_number)
    VALUES (?, ?, ?, ?, ?, ?);
    ''',
    (order_id, login_customer_id, order_item, total, order_date, dining_table)
    )
    conn.commit()

    conn.close()
    print()
    print("Here is your order id, you can use it to check your order.")
    print("-->",order_id)
    print()
    print("1 View Receipt   2 Logout")
    selection = int(input("Your Selection: "))
    if selection == 1:
        customer_view_receipt()
    elif selection == 2:
        print("Logout Succesful!")
        homescreen()
    else:
        print("Invalid selection, please try again.")
        customer()


# for customer to view their receipts
def customer_view_receipt():
    print()
    print("||----------------- View Receipt -----------------||")
    print()
    conn = sqlite3.connect("pizza.db")
    cursor = conn.cursor()

    menu = cursor.execute('''
            SELECT item, price FROM menu WHERE item IN ({0})
            '''.format(', '.join('?' for _ in current_order)), 
            current_order).fetchall()
        
    orders = ', '.join(map(str, menu))

    conn = sqlite3.connect("pizza.db")

    cursor = conn.cursor()
    cursor.execute('''
    SELECT order_id, item, price, order_date, table_number FROM orders WHERE order_id=?
    ''',
    ([order_id])
    )

    for row in cursor:
        print('******************************')
        print('            Receipt            ')
        print('******************************')
        print(f'Order ID       ==>',row[0])
        print(f'Dining Table   ==>',row[4])
        print(f'Order Item     ==>',orders)
        print(f'Order Quantity ==>',len(current_order))
        print('------------------------------')
        print(f'Total Price    ==> RM',str(row[2]))
        print('------------------------------')
        print('          THANK YOU!          ')
        customer()


# customer check order
def vieworder():
    print()
    print("||------------------ Check Order ------------------||")
    print()
    print("Please enter order id to check previous order:")
    input_order_id = input("Order id: ")
    if is_matched_order_id(input_order_id):
        conn = sqlite3.connect("pizza.db")

        cursor = conn.cursor()
        cursor.execute('''
        SELECT order_id, item, order_date, table_number FROM orders WHERE order_id=?
        ''',
        ([input_order_id])
        )

        for row in cursor:
            print()
            print(f'Order id            >>',row[0])
            print(f'Order date          >>',row[2])
            print(f'Item')
            print('>>')
            print(row[1])
            print(f'Dining table number >>',row[3])
        print()
        customer()

    else:
        print()
        print('Invalid Order ID.Please Try Again.Thank you!')
        vieworder()



# create table for employee info
def create_table_employee_with_data():
    conn = sqlite3.connect("pizza.db")

    conn.execute('''
    DROP TABLE IF EXISTS employee;
    ''')

    conn.execute('''
    CREATE TABLE IF NOT EXISTS employee
    (
    employee_id             TEXT   PRIMARY KEY   NOT NULL,    
    password                TEXT   NOT NULL,
    employee_name           TEXT,
    phone                   TEXT,
    postcode                TEXT,
    address                 TEXT,
    registration_date       TEXT
    )
    ''')


# login and signup(employee)
def menu_employee():
    print()
    print('================== Employee Menu ===================')
    print('1 Sign up') 
    print('2 Login')
    selection = int(input("Your selection: "))
    if selection == 1:
        employee_register()
    elif selection == 2:
        employee_login()
    else:
        print("Invalid selection. Please choose a valid number. Thank you!")
        homescreen()


def employee_register():
    print()
    print('============== Welcome to Sign up page ==============')
    employee_id = input("Enter your employee ID: ")    
    password = input("Enter your password: ")
    employee_name = input("Enter your employee full name: ")
    phone = input("Enter your phone number: ")
    postcode = input("Enter your postcode: ")
    address = input("Enter you address city: ")
    now = datetime.datetime.now()
    registration_date = now.strftime('%d/%m/%Y')


    conn = sqlite3.connect("pizza.db")

    conn.execute('''
    INSERT OR IGNORE INTO employee (employee_id, password, employee_name, phone, postcode, address, registration_date)
    VALUES (?, ?, ?, ?, ? ,?, ?)
    ''',
    (employee_id, password, employee_name, phone, postcode, address, registration_date)
    )
    conn.commit()

    conn.close()

    print("Register successful!")
    print()
    menu_employee()


def employee_login():
    global employee_id
    print()
    print('============= Welcome to Employee Login =============')
    employee_id = input("Enter Employee ID: ")
    password = input("Enter your password: ")

    is_matched = False
 
    conn = sqlite3.connect("pizza.db")

    cursor = conn.cursor()

    cursor.execute('''
    SELECT employee_id, password FROM employee
    WHERE employee_id = ? AND password = ?;
    ''',
    (employee_id, password)
    )

    if ( len(cursor.fetchall()) == 1 ):
        is_matched = True
        print('Login Successfully!')
        employee_system()
    else:
        print("Login failed, please try again.")
        employee_login()

    conn.close()


# #service for employee
def employee_system():
    print()
    print('-----------------------------------------------------')
    print('|                  Employee System                  |')
    print('-----------------------------------------------------')
    print('1.Personal Information   2.Food Menu')
    print('3.Dining table status    4.Sort the customers')
    print('5.Delete Order           6.Sales report(day)')
    print('7.Logout')
    option = input('Choose: ')
    if option == '1':
        personal_info()
    elif option == '2':
        food_menu()
    elif option == '3':
        table_status()
    elif option == '4':
        sort_customer()
    elif option == '5':
        delete_order()
    elif option == '6':
        report()
    elif option == '7':
        print('Successful logout!')
        homescreen()
    else:
        print('Please choose a valid number.Thank you!')
        employee_system()


# for employee to view and update info
def personal_info():
    print('*****************************************************')
    print('---Choose---')
    print('1. View Personal Information')   
    print('2. Update Personal Information')
    select = input('------>')

    if select == '1':
        employee_view()
    elif select == '2':
        employee_update()
    else:
        print('Invalid selection.Please choose a valid number.Thank you!')
        personal_info()

def employee_view():
    global employee_id
    print()
    print('============= View Personal Information =============')

    conn = sqlite3.connect("pizza.db")

    cursor = conn.cursor()
    cursor.execute('''
    SELECT employee_id, password, employee_name, phone, postcode, address, registration_date FROM employee WHERE employee_id = ?
    ''',
    ([employee_id])
    )

    for row in cursor:
        print(f'Employee id:',row[0])
        print(f'Password:',row[1])
        print(f'Employee name:',row[2])
        print(f'Phone:', row[3])
        print(f'Postcode:', row[4])
        print(f'Address:', row[5])
        print(f'Registration date:', row[6])
        employee_system()


def employee_update():
    global employee_id
    print()
    print('============ Update Personal Information ============')
    print('1. Change your name')
    print('2. Change your phone number')
    print('3. Change your postcode')
    print('4. Change your address')
    print('5. Change your password')
    print('Please select the number of the personal information you want to update.')
    select = input('---->')
    conn = sqlite3.connect("pizza.db")
    cursor = conn.cursor()

    if select == '1':
       employee_new_name = input("Enter your name: ")
       cursor.execute('''
       UPDATE employee SET employee_name=? WHERE employee_id=?
       ''',
       (employee_new_name, employee_id)
        )
       conn.commit()
       conn.close()
       print("Update Successful!")
       employee_system()
                    
    elif select == '2':
        employee_new_phone = input("Enter your phone number: ")
        cursor.execute('''
        UPDATE employee SET phone =? WHERE employee_id=?
        ''',
        (employee_new_phone, employee_id)
        )
        conn.commit()
        conn.close()
        print("Update Successful!")
        employee_system()

    elif select == '3':
        employee_new_postcode = input("Enter your postcode: ")
        cursor.execute('''
        UPDATE employee SET postcode=? WHERE employee_id=?
        ''',
        (employee_new_postcode, employee_id)
        )
        conn.commit()
        conn.close()
        print("Update Successful!")
        employee_system()

    elif select == '4':
        employee_new_address = input("Enter your address: ")
        cursor.execute('''
        UPDATE employee SET address =? WHERE employee_id=?
        ''',
        (employee_new_address, employee_id)
        )
        conn.commit()
        conn.close()
        print("Update Successful!")
        employee_system()

    elif select == '5':
        employee_new_password = input("Enter your password: ")
        cursor.execute('''
        UPDATE employee SET password =? WHERE employee_id=?
        ''',
        (employee_new_password, employee_id)
        )
        conn.commit()
        conn.close()
        print("Update Successful!")
        employee_system()

    else:
        print('Invalid number,please try again!')
        

# for employee to view/update/insert/delete food menu
def food_menu():
    print()
    print("===================== Food Menu =====================")
    print("1 View Menu     2 Insert Menu")
    print("3 Update Menu   4 Delete Menu")
    selection = int(input("Your selection: "))
    if selection == 1:
        view_menu()
    elif selection == 2:
        insert_menu()
    elif selection == 3:
        update_menu()
    elif selection == 4:
        delete_menu()
    else:
        print("Invalid selection.Please choose a valid number.Thank you!")
        food_menu()



# create table for food menu
def insert_into_table_menu():
    conn = sqlite3.connect("pizza.db")

    conn.execute('''
    DROP TABLE IF EXISTS menu;
    ''')

    conn.execute('''
    CREATE TABLE IF NOT EXISTS menu
    (
    item            TEXT       PRIMARY KEY     NOT NULL,
    price           INTEGER    NOT NULL
    )
    ''')
    conn.commit()
    
    food_menu = [('Triple Chicken',10),
            ('Island Supreme',10),
            ('Chicken Supreme',10),
            ('Hawaii Supreme',10),
            ]
    conn.executemany('''
    INSERT OR IGNORE INTO menu(item, price)
    VALUES (?, ?);
    ''',
    food_menu
    )
    conn.commit()

    conn.close()


# for employee to view food menu
def view_menu():
    print()
    print("================== View Food Menu ==================")
    conn = sqlite3.connect("pizza.db")

    cursor = conn.cursor()
    cursor.execute('''
    SELECT item, price FROM menu
    ''')

    for row in cursor:
        print(row[0], row[1])
    print()

    cursor.close()
    employee_system()
    conn.close()


# for employee to insert food into menu
def insert_menu():
    print()
    print("*************** Insert Food Into Menu **************")
    item = input("Enter item: ")
    price = int(input("Enter price: "))
    conn = sqlite3.connect("pizza.db")
    conn.execute('''
    INSERT OR IGNORE INTO menu(item, price)
    VALUES (?, ?);
    ''',
    (item, price)
    )
    conn.commit()
    print("Insert successful!")
    conn.close()
    employee_system()


# for employee to update food menu
def update_menu():
    print()
    print("==================== Update Menu ====================")
    print("1 Update item   2 Update Price")
    selection = int(input("Your selection: "))
    conn = sqlite3.connect('pizza.db')
    cursor = conn.cursor()
    
    if selection == 1:
        item = input("Enter item want update: ")
        update_item = input("Enter item: ")
        cursor.execute('''
        UPDATE menu SET item=? WHERE item=?
        ''',
        (update_item, item)
        )
        conn.commit()
        print("Update Successful!")
        employee_system()


    elif selection == 2:
        item = input("Enter item want update: ")
        update_price = int(input("Enter price: "))
        cursor.execute('''
        UPDATE menu SET price =? WHERE item = ?
        ''',
        (update_price,item)
        )
        conn.commit()
        print('Update Successfull!')
        employee_system()
        
    else:
        print("Invalid selection.Please choose a valid number.Thank you!")
        conn.commit()
        update_menu()


# for employee to delete foods from menu
def delete_menu():
    print()
    print("************ Delete Foods from the Menu ************")
    delete_item = input("Enter item need to delete: ")
    conn = sqlite3.connect('pizza.db')
    cursor = conn.cursor()

    cursor.execute('''
    DELETE FROM menu WHERE item = ?
    ''',
    ([delete_item]) 
    )
    conn.commit()
    print('Delete Successful!')
    employee_system()


# for employee to view/update table status
def table_status():
    print()
    print("**************** Dining Table Status ****************")
    print("1 Update Table Status   2 View Table Status")
    selection = int(input("Your selection: "))
    if selection == 1:
        update_table_status()
    elif selection == 2:
        view_table_status()
    else:
        print("Invalid selection.Please choose a valid number.Thank you!")
        table_status()


# create table for table status
def employee_insert_table():
    conn = sqlite3.connect("pizza.db")

    conn.execute('''
    CREATE TABLE IF NOT EXISTS tables
    (
    table_number     INTEGER       PRIMARY KEY     NOT NULL,
    status           TEXT          NOT NULL
    )
    ''')

    table_status = [(1,'Available'),
                    (2,'Available'),
                    (3,'Available'),
                    (4,'Available'),
                    (5,'Available'),
                    (6,'Available'),
                    (7,'Available'),
                    (8,'Available'),
                    (9,'Available'),
                    (10,'Available'),
                    ]

    conn.executemany('''
    INSERT OR IGNORE INTO tables(table_number, status)
    VALUES (?, ?);
    ''',
    table_status
    )
    conn.commit()

    conn.close()
    employee_system()


# for employee to view the table status
def view_table_status():
    print()
    print("================= View Table Status =================")
    print()
    conn = sqlite3.connect('pizza.db')
    cursor = conn.cursor()
    cursor.execute('''
    SELECT table_number,status FROM tables
    ''')
    for row in cursor:
        print(row[0], row[1])
    print()

    conn.close()
    employee_system()

# for employee to update the table status
def update_table_status():
    print()
    print("================ Update Table Status ================")
    print("Table 1  Table 2")
    print("Table 3  Table 4")
    print("Table 5  Table 6")
    print("Table 7  Table 8")
    print("Table 9  Table 10")
    selection = int(input("Which number want to update?: "))
    conn = sqlite3.connect('pizza.db')
    cursor = conn.cursor()

    if selection == 1:
        status = input("Enter status: ")
        cursor.execute('''
        UPDATE tables SET status=? WHERE table_number=?
        ''',
        (status, 1)
        )
        conn.commit()
        print("Update Successful!")
        employee_system()

    elif selection == 2:
        status = input("Enter status: ")
        cursor.execute('''
        UPDATE tables SET status=? WHERE table_number=?
        ''',
        (status, 2)
        )
        conn.commit()
        print("Update Successful!")
        employee_system()

    elif selection == 3:
        cursor.execute('''
        UPDATE tables SET status=? WHERE table_number=?
        ''',
        (status, 3)
        )
        conn.commit()
        print("Update Successful!")
        employee_system()

    elif selection == 4:
        status = input("Enter status: ")
        cursor.execute('''
        UPDATE tables SET status=? WHERE table_number=?
        ''',
        (status, 4)
        )
        conn.commit()
        print("Update Successful!")
        employee_system()

    elif selection == 5:
        status = input('Enter status: ')
        cursor.execute('''
        UPDATE tables SET status=? WHERE table_number=?
        ''',
        (status, 5)
        )
        conn.commit()
        print("Update Successful!")
        employee_system()

    elif selection == 6:
        status = input('Enter status: ')
        cursor.execute('''
        UPDATE tables SET status=? WHERE table_number=?
        ''',
        (status, 6)
        )
        conn.commit()
        print("Update Successful!")
        employee_system()

    elif selection == 7:
        status = input("Enter status: ")
        cursor.execute('''
        UPDATE tables SET status=? WHERE table_number=?
        ''',
        (status, 7)
        )
        conn.commit()
        print("Update Successful!")
        employee_system()

    elif selection == 8:
        status = input("Enter status: ")
        cursor.execute('''
        UPDATE tables SET status=? WHERE table_number=?
        ''',
        (status, 8)
        )
        conn.commit()
        print("Update Successful!")
        employee_system()

    elif selection == 9:
        status = input("Enter status: ")
        cursor.execute('''
        UPDATE tables SET status=? WHERE table_number=?
        ''',
        (status, 9)
        )
        conn.commit()
        print("Update Successful!")
        employee_system()

    elif selection == 10:
        status = input("Enter status: ")
        cursor.execute('''
        UPDATE tables SET status=? WHERE table_number=?
        ''',
        (status, 10)
        )
        conn.commit()
        print("Update Successful!")
        employee_system()

    else:
        print("Invalid selection.Please choose a valid number.Thank you!")                                                                                   
        conn.close()
        update_table_status()


# for employee to sort the customers
def sort_customer():
    print()
    print('Sort by')
    print('1. Postcode')  
    print('2. UserName')
    print('Print enter the number of which the list be sorted by?')
    sort = int(input('---->'))
    while sort not in (1,2):
         print('Invalid number. Please reenter the number.')
         print('')
         sort = int(input("Please enter the number of which the list be sorted by?---->"))

    conn = sqlite3.connect("pizza.db")

    cursor = conn.cursor()
    if sort == 1:
        sql = "SELECT * FROM customer ORDER BY customer_postcode"
        cursor.execute(sql)
        for x in cursor:
            print(f'Customer id:',x[0])
            print(f'Password:',x[1])
            print(f'Customer name:',x[2])
            print(f'Phone:', x[3])
            print(f'Postcode:', x[4])
            print(f'Address:', x[5])
            print(f'Registration date:', x[6])
            print()
        employee_system()
    
    elif sort == 2:
        sql = "SELECT * FROM customer ORDER BY customer_name"
        cursor.execute(sql)
        for x in cursor:
            print(f'Customer id:',x[0])
            print(f'Password:',x[1])
            print(f'Customer name:',x[2])
            print(f'Phone:', x[3])
            print(f'Postcode:', x[4])
            print(f'Address:', x[5])
            print(f'Registration date:', x[6])
            print()
        employee_system()


# for employee to delete customers' order
def delete_order():
    print()
    print("||----------------- Delete Order -----------------||")
    delete_order = input("Enter order id want delete: ")
    conn = sqlite3.connect("pizza.db")
    cursor = conn.cursor()

    cursor.execute('''
    DELETE FROM orders WHERE order_id = ?;
    ''',
    ([delete_order])
    )
    conn.commit()
    print("Delete succesful!")
    conn.close
    employee_system()


# for employee to view daily sales report
def report():
    print()
    print('------------------------------------')
    print("|              Sales               |")
    print('------------------------------------')
    print("Enter date of report: mm/dd/yy")
    report_date = input()
    conn = sqlite3.connect("pizza.db")
    conn.row_factory = lambda cursor, row: row[0]
    cursor = conn.cursor()
    cursor.execute('''
    SELECT price FROM orders WHERE order_date=?
    ''',
    ([report_date])
    )

    rows = cursor.fetchall()
    total_sales = sum(rows)
        
    print("||------- SALES REPORT -------||")
    print(f'Report Date:', report_date)
    print(f'Total Sales: ',total_sales)
    employee_system()
    

homescreen()