import mysql.connector
import random
from datetime import datetime

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sankar@123",  
    database="bank_system"
)
cursor = db.cursor()

def register_user():
    while True:
        name = input('Enter Your Name: ')
        if name.isalpha():
            name=name
            break
        else:
            print('invalid Name Pattern')
            print('Enter Name is in Characters only')
    while True:
        mobile_no = int(input('Enter Mobile Number: '))
        mobile = str(mobile_no)
        if len(mobile) == 10 and mobile[0] in "6789":
            break
        else:
            print('Enter valid 10-digit mobile number starting with 6/7/8/9')

    while True:   
        pin = int(input('Set 4-digit PIN: '))
        if len(str(pin)) == 4:
            break
        else:
            print('Set 4-digit PIN only')
    acc_type=['Savings','Current','savings','current']
    while True:
        account_type = input('Enter Account Type (Savings/Current): ')
        if account_type in acc_type:
            break
        else:
            print('Give the Correct Account Type')
            
    account_no = random.randint(100000000000, 999999999999)
    sql = 'INSERT INTO user(name, mobile_no, account_no, pin, action_type, balance) VALUES (%s, %s,%s, %s, %s, %s)'
    cursor.execute(sql, (name, mobile_no, account_no, pin, account_type, 0))
    db.commit()

    print('Registration Successful')
    cursor.execute('SELECT account_no FROM user WHERE mobile_no=%s', (mobile_no,))
    print('Your Account Number:', cursor.fetchone()[0])

def insert_transaction(account_no, action_type, amount):
    cursor.execute("SELECT balance_after FROM transactions WHERE account_no=%s ORDER BY id DESC LIMIT 1", (account_no,))
    result = cursor.fetchone()

    if result:
        current_balance = result[0]
    else:
        current_balance = 0  

    if action_type.lower() == "credit":
        new_balance = current_balance + amount
    elif action_type.lower() == "debit":
        if amount > current_balance:
            print("Insufficient balance!")
            
        new_balance = current_balance - amount
    else:
        print("Invalid action_type")


    formatted_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO transactions (account_no, action_type, amount, balance_after, date_time)
        VALUES (%s, %s, %s, %s, %s)
    """, (account_no, action_type, amount, new_balance, formatted_datetime))

    cursor.execute("UPDATE user SET balance=%s WHERE account_no=%s", (new_balance, account_no))

    db.commit()
    print(f"{action_type} ₹{amount} → Balance: ₹{new_balance}")

def user_login():
    while True:
        acc_no = int(input('Enter Your Account Number: '))
        if len(str(acc_no)) == 12:
            break
        else:
            print('Enter 12-digit account number only')
    pin = int(input('Enter 4-digit Pin: '))
    cursor.execute('SELECT * FROM user WHERE account_no=%s AND pin=%s', (acc_no, pin))
    user = cursor.fetchone()
    if user:
        print(f"Welcome {user[0]}!")
        user_menu(acc_no)
    else:
        print('Enter correct account number and pin')
        print('Invalid Login')

def view_account(acc_no):
    cursor.execute('SELECT name,account_no,action_type,balance FROM user WHERE account_no=%s', (acc_no,))
    print(cursor.fetchone())

def debit_amount(acc_no):
    amt = float(input('Enter how much amount to debit: '))
    insert_transaction(acc_no, "Debit", amt)   

def credit_amount(acc_no):
    amt = float(input('Enter how much amount to credit: '))
    insert_transaction(acc_no, "Credit", amt)  

def change_pin(acc_no):
    old_pin = int(input('Enter your old pin: '))
    cursor.execute('SELECT pin FROM user WHERE account_no=%s', (acc_no,))
    if cursor.fetchone()[0] == old_pin:
        new_pin = int(input('Enter new pin: '))
        cursor.execute('UPDATE user SET pin=%s WHERE account_no=%s', (new_pin, acc_no))
        db.commit()
        print('Pin Changed Successfully')
    else:
        print('Incorrect Pin')

def check_balance(acc_no):
    cursor.execute('SELECT balance FROM user WHERE account_no = %s', (acc_no,))
    result = cursor.fetchone()
    if result:
        print(f"Your current balance is: ₹{result[0]:.2f}")
    else:
        print("Account not found.")

def view_statement(acc_no, start_date, end_date):
    query = """
    SELECT * FROM transactions 
    WHERE account_no = %s AND DATE(date_time) BETWEEN %s AND %s
    ORDER BY date_time
    """
    cursor.execute(query, (acc_no, start_date, end_date))
    rows = cursor.fetchall()
    if rows:
        for row in rows:
            print(row)
    else:
        print("No transactions found in the given date range.")



def admin_login():
    admin_id = input('Enter Admin ID: ')
    password = int(input('Enter 6-digit Password: '))
    cursor.execute('SELECT * FROM admins')
    row = cursor.fetchall()
    for i in row:
        if i[0] == admin_id and i[1] == password:
            print('Admin Login Successfully')
            admin_menu()
            return
    print('Invalid Admin Credentials')

def view_all_users():
    cursor.execute('SELECT * FROM user')
    for row in cursor.fetchall():
        print(row)

def view_user_details():
    acc_no = int(input('Enter Account Number: '))
    cursor.execute('SELECT * FROM user WHERE account_no=%s', (acc_no,))
    print(cursor.fetchone())

def view_user_transactions():
    acc_no = int(input('Enter Account Number: '))
    cursor.execute('SELECT * FROM transactions WHERE account_no=%s', (acc_no,))
    for row in cursor.fetchall():
        print(row)

def view_day_transactions():
    date = input('Enter Date (YYYY-MM-DD): ')
    cursor.execute('SELECT * FROM transactions WHERE DATE(date_time)=%s', (date,))
    for row in cursor.fetchall():
        print(row)

def user_menu(acc_no):
    while True:
        print('\n1. View Account\n2. Debit\n3. Credit\n4. Change PIN\n5. Check Balance\n6. View Statement\n7. Logout')
        choice = int(input('Choose one option: '))
        if choice == 1:
            view_account(acc_no)
        elif choice == 2:
            debit_amount(acc_no)
        elif choice == 3:
            credit_amount(acc_no)
        elif choice == 4:
            change_pin(acc_no)
        elif choice == 5:
            check_balance(acc_no)
        elif choice == 6:
            from datetime import datetime

            def is_valid_date(date_str):
                try:
                    datetime.strptime(date_str, "%Y-%m-%d")
                    return True
                except ValueError:
                    return False
            while True:
                start_date = input("Enter Start Date (YYYY-MM-DD): ")
                end_date = input("Enter End Date (YYYY-MM-DD): ")

                if is_valid_date(start_date) and is_valid_date(end_date):
                    transactions = view_statement(acc_no, start_date, end_date)

                else:
                    print("Invalid date format. Please use YYYY-MM-DD.")                        
            
        elif choice == 7:
            print('Logout Successfully')
            break

def admin_menu():
    while True:
        print('\n1. View All Users\n2. View User Details\n3. View User Transactions\n4. View Day Transactions\n5. Logout')
        choice = int(input('Choose one option: '))
        if choice == 1:
            view_all_users()
        elif choice == 2:
            view_user_details()
        elif choice == 3:
            view_user_transactions()
        elif choice == 4:
            view_day_transactions()
        elif choice == 5:
            break

while True:
    print('\n=== BANK MANAGEMENT SYSTEM ===')
    print('\n1. User\n2. Admin\n3. Exit')
    ch = int(input('Choose one option: '))
    if ch ==1:
        print('\n1. user registration \n2. user login')
        ch=int(input('Choose one option:'))
        if ch == 1:
            register_user()
        elif ch == 2:
            user_login()
    elif ch == 2:
        print('Admin Login')
        admin_login()
    elif ch == 3:
        print("Exiting...")
        break


