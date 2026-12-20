"""
Name: Samarjeet Singh
Roll Number: RU-25-11268
Unit: 3 - Object-Oriented Programming in Python
Question Number: 3.1 - Multi-Account Banking Application
"""

from datetime import datetime


class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, holder_name, opening_balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain exactly 10 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = str(account_number)
        self.holder_name = holder_name
        self.__balance = round(float(opening_balance), 2)
        self.transaction_history = []
        BankAccount.total_accounts += 1
        self._record("Account created", opening_balance)

    def _record(self, action, amount):
        self.transaction_history.append({
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "action": action,
            "amount": round(float(amount), 2),
            "balance": round(self.__balance, 2),
        })

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        amount = float(amount)
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance = round(self.__balance + amount, 2)
        self._record("Deposit", amount)
        return self.__balance

    def withdraw(self, amount):
        amount = float(amount)
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Overdraft protection: insufficient balance.")
        self.__balance = round(self.__balance - amount, 2)
        self._record("Withdrawal", amount)
        return self.__balance

    def transfer(self, recipient, amount):
        if not isinstance(recipient, BankAccount):
            raise TypeError("Recipient must be a BankAccount object.")
        if recipient is self:
            raise ValueError("Cannot transfer to the same account.")
        amount = float(amount)
        if amount <= 0:
            raise ValueError("Transfer amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Overdraft protection: insufficient balance.")
        self.__balance = round(self.__balance - amount, 2)
        recipient.__balance = round(recipient.__balance + amount, 2)
        self._record(f"Transfer to {recipient._account_number}", amount)
        recipient._record(f"Transfer from {self._account_number}", amount)

    @classmethod
    def update_interest_rate(cls, new_rate):
        new_rate = float(new_rate)
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(account_number):
        return str(account_number).isdigit() and len(str(account_number)) == 10

    def display(self):
        print(f"Account: {self._account_number} | Holder: {self.holder_name} | Balance: ₹{self.__balance:.2f}")


def run_demo():
    first = BankAccount("1000000001", "Aarav", 5000)
    second = BankAccount("1000000002", "Diya", 1500)
    first.deposit(500)
    first.transfer(second, 1000)
    first.display()
    second.display()
    print("Total accounts:", BankAccount.total_accounts)
    print("Interest rate:", BankAccount.interest_rate, "%")
    print("First account transactions:", len(first.transaction_history))


def main():
    accounts = {}
    while True:
        print("\n========== BANKING APPLICATION ==========")
        print("1. Create account")
        print("2. List accounts")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Transfer")
        print("6. View transaction history")
        print("7. Update bank interest rate")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                number = input("Enter a 10-digit account number: ").strip()
                if number in accounts:
                    raise ValueError("This account number already exists.")
                name = input("Account holder name: ").strip()
                opening = float(input("Opening balance: "))
                accounts[number] = BankAccount(number, name, opening)
                print("Account created successfully.")
            elif choice == "2":
                if not accounts:
                    print("No accounts available.")
                for account in accounts.values():
                    account.display()
            elif choice in {"3", "4"}:
                number = input("Account number: ").strip()
                account = accounts[number]
                amount = float(input("Amount: "))
                new_balance = account.deposit(amount) if choice == "3" else account.withdraw(amount)
                print(f"Transaction successful. New balance: ₹{new_balance:.2f}")
            elif choice == "5":
                source = accounts[input("Sender account number: ").strip()]
                recipient = accounts[input("Receiver account number: ").strip()]
                amount = float(input("Transfer amount: "))
                source.transfer(recipient, amount)
                print("Transfer completed successfully.")
            elif choice == "6":
                account = accounts[input("Account number: ").strip()]
                for transaction in account.transaction_history:
                    print(transaction)
            elif choice == "7":
                rate = float(input("New annual interest rate (%): "))
                BankAccount.update_interest_rate(rate)
                print("Interest rate updated to", BankAccount.interest_rate, "%")
            elif choice == "0":
                print("Total accounts created:", BankAccount.total_accounts)
                break
            else:
                print("Invalid choice. Please try again.")
        except (KeyError, ValueError, TypeError) as error:
            print("Unable to complete request:", error)


if __name__ == "__main__":
    import sys
    if "--demo" in sys.argv:
        run_demo()
    else:
        main()
