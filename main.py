import json
import os
from datetime import datetime
from decimal import Decimal, InvalidOperation


class Account:

    def __init__(self, balance, account, IFSCCode, name, password):
        self.balance = Decimal(str(balance))
        self.account = str(account)
        self.IFSCCode = IFSCCode
        self.name = name
        self.password = password
        self.transactions = []

    # Password verification
    def verify_password(self):
        for attempt in range(3):
            password = input("Enter your password: ")

            if password == self.password:
                print("Login Successful!")
                return True
            else:
                print("Incorrect Password!")

        print("Maximum attempts reached!")
        return False

    # Display account details
    def display_details(self):
        print("\n----- Account Details -----")
        print(f"Account Holder: {self.name}")
        print(f"Account Number: {self.account}")
        print(f"IFSC Code: {self.IFSCCode}")
        print(f"Available Balance: Rs {self.balance:.2f}")

    # Record transactions
    def add_transaction(self, transaction_type, amount):
        transaction = {
            "type": transaction_type,
            "amount": str(amount),
            "date": datetime.now().strftime("%d-%m-%Y"),
            "time": datetime.now().strftime("%H:%M:%S")
        }

        self.transactions.append(transaction)

    # Deposit money
    def credit(self, amount):
        if amount <= 0:
            print("Enter a valid amount!")
        else:
            self.balance += amount
            self.add_transaction("Deposit", amount)

            print("Money deposited successfully!")
            print(f"Available Balance: Rs {self.balance:.2f}")

    # Withdraw money
    def debit(self, amount):
        if amount <= 0:
            print("Enter a valid amount!")

        elif amount > self.balance:
            print("Insufficient Balance!")

        else:
            self.balance -= amount
            self.add_transaction("Withdrawal", amount)

            print("Money withdrawn successfully!")
            print(f"Available Balance: Rs {self.balance:.2f}")

    # Check balance
    def check_balance(self):
        print(f"Current Balance: Rs {self.balance:.2f}")

    # Mini statement
    def mini_statement(self):
        print("\n----- MINI STATEMENT -----")

        if not self.transactions:
            print("No transactions available.")
        else:
            for transaction in self.transactions[-5:]:
                print("-------------------------")
                print(f"Type: {transaction['type']}")
                print(f"Amount: Rs {transaction['amount']}")
                print(f"Date: {transaction['date']}")
                print(f"Time: {transaction['time']}")

    # Save account data in JSON
    def save_data(self):
        data = {
            "balance": str(self.balance),
            "account": self.account,
            "IFSCCode": self.IFSCCode,
            "name": self.name,
            "password": self.password,
            "transactions": self.transactions
        }

        with open("account.json", "w") as file:
            json.dump(data, file, indent=4)

    # Load account data from JSON
    @classmethod
    def load_data(cls):
        if os.path.exists("account.json"):
            with open("account.json", "r") as file:
                data = json.load(file)

            account = cls(
                data["balance"],
                data["account"],
                data["IFSCCode"],
                data["name"],
                data["password"]
            )

            account.transactions = data["transactions"]
            return account

        return cls(12000, "123456789", "SBIN0000000",
                   "Demo User", "2468")


# Create or load account
acc1 = Account.load_data()

# Main menu
while True:

    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Account Details")
    print("2. Check Balance")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Mini Statement")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    # Account details
    if choice == "1":
        if acc1.verify_password():
            acc1.display_details()

    # Check balance
    elif choice == "2":
        if acc1.verify_password():
            acc1.check_balance()

    # Deposit money
    elif choice == "3":
        if acc1.verify_password():
            try:
                amount = Decimal(input("Enter deposit amount: Rs "))
                acc1.credit(amount)
                acc1.save_data()

            except InvalidOperation:
                print("Please enter a valid number!")

    # Withdraw money
    elif choice == "4":
        if acc1.verify_password():
            try:
                amount = Decimal(input("Enter withdrawal amount: Rs "))
                acc1.debit(amount)
                acc1.save_data()

            except InvalidOperation:
                print("Please enter a valid number!")

    # Mini statement
    elif choice == "5":
        if acc1.verify_password():
            acc1.mini_statement()

    # Exit
    elif choice == "6":
        acc1.save_data()
        print("Thank you for using Bank Management System!")
        break

    else:
        print("Invalid choice! Please select between 1 and 6.")1
        