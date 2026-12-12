from abc import ABC, abstractmethod


class Account(ABC):
    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def display_info(self):
        pass


class BankAccount(Account):
    bank_name = "National Bank"
    total_accounts = 0

    def __init__(self, account_number, owner_name, balance):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Invalid account number")

        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance

        BankAccount.total_accounts += 1

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Balance must be numeric")
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = value

    def display_info(self):
        print("Account Owner:", self.owner_name)
        print("Account Number:", self.account_number)
        print("Current Balance:", self.balance, "EGP")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposit successful.")
        else:
            print("Deposit failed: Amount must be greater than zero.")
        print("Current Balance:", self.balance, "EGP")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal failed: Amount must be greater than zero.")
        elif amount > self.balance:
            print("Withdrawal failed: Insufficient balance.")
        else:
            self.balance -= amount
            print("Withdrawal successful.")
        print("Current Balance:", self.balance, "EGP")

    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts

    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name

    @staticmethod
    def validate_account_number(account_number):
        return len(account_number) == 10 and account_number.isdigit()


# Test cases
account1 = BankAccount("1234567890", "mohamed ali", 5000)
account2 = BankAccount("2345678901", "omar mohamed", 3000)
account3 = BankAccount("3456789012", "ahmed mohamed", 7000)

account1.display_info()

print("Depositing 1000 EGP...")
account1.deposit(1000)

print("Depositing -200 EGP...")
account1.deposit(-200)

print("Withdrawing 1500 EGP...")
account1.withdraw(1500)

print("Withdrawing 7000 EGP...")
account1.withdraw(7000)

print("Balance using property:", account1.balance)

try:
    account1.balance = -500
except ValueError as error:
    print("Invalid balance:", error)

try:
    invalid_account = BankAccount("4567890123", "Sara Ali", -100)
except ValueError as error:
    print("Account creation failed:", error)

try:
    invalid_account = BankAccount("12345AB", "Sara Ali", 1000)
except ValueError as error:
    print("Account creation failed:", error)

BankAccount.change_bank_name("Egypt Bank")
print("New bank name:", BankAccount.bank_name)

print("Total Accounts:", BankAccount.get_total_accounts())

try:
    account = Account()
except TypeError as error:
    print("Abstract class error:", error)
