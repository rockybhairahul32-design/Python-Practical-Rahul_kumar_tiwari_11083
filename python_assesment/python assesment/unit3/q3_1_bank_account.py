# Multi-Account Banking Application
from datetime import datetime


class BankAccount:
    total_accounts = 0
    interest_rate = 4.0          # percent

    def __init__(self, account_number, holder, balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be 8-12 digits.")
        self._account_number = account_number       # protected
        self.holder = holder
        self.__balance = float(balance)             # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", balance)

    # ---- helpers ----
    def _log(self, kind, amount):
        self.history.append(f"{datetime.now():%Y-%m-%d %H:%M:%S} | {kind:<12}| {amount:>10.2f} | Bal: {self.__balance:.2f}")

    @property
    def balance(self):
        return self.__balance

    @property
    def account_number(self):
        return self._account_number

    # ---- operations ----
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:                 # overdraft protection
            raise ValueError("Insufficient funds (overdraft not allowed).")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self._log("TRANSFER OUT", amount)
        other._log("TRANSFER IN", amount)

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self._log("INTEREST", interest)

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(num):
        return str(num).isdigit() and 8 <= len(str(num)) <= 12

    def __str__(self):
        return f"{self.holder} | A/C {self._account_number} | Balance: {self.__balance:.2f}"


accounts = {}


def get_account(prompt="Account number: "):
    num = input(prompt).strip()
    if num not in accounts:
        raise KeyError("Account not found.")
    return accounts[num]


MENU = """
1. Create account   2. Deposit     3. Withdraw    4. Transfer
5. Show history     6. Add interest 7. Change rate 8. List accounts  0. Exit"""
while True:
    print(MENU)
    ch = input("Choice: ").strip()
    try:
        if ch == "1":
            num = input("New account number (8-12 digits): ").strip()
            if num in accounts:
                raise ValueError("Account already exists.")
            accounts[num] = BankAccount(num, input("Holder name: "), float(input("Opening balance: ")))
            print("Account created.")
        elif ch == "2":
            get_account().deposit(float(input("Amount: ")))
        elif ch == "3":
            get_account().withdraw(float(input("Amount: ")))
        elif ch == "4":
            src, dst = get_account("From account: "), get_account("To account: ")
            src.transfer(dst, float(input("Amount: ")))
            print("Transfer successful.")
        elif ch == "5":
            print(*get_account().history, sep="\n")
        elif ch == "6":
            get_account().add_interest()
        elif ch == "7":
            BankAccount.set_interest_rate(float(input("New rate %: ")))
        elif ch == "8":
            print(*accounts.values(), sep="\n")
            print("Total accounts:", BankAccount.total_accounts, "| Interest rate:", BankAccount.interest_rate, "%")
        elif ch == "0":
            break
        else:
            print("Invalid choice.")
    except (ValueError, KeyError) as e:
        print("Error:", e)
