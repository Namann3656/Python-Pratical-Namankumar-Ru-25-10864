# Name: Naman Kumar
# Roll Number: ERP-RU-25-10864
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 4.5

    def __init__(self, acc_no, holder, balance=0.0):
        self._acc_no = acc_no
        self.holder = holder
        self.__balance = balance
        self.transactions = [f"Account opened with balance: Rs. {balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def is_valid_acc_no(acc_no):
        return acc_no.isdigit() and 5 <= len(acc_no) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate):
        cls.interest_rate = new_rate

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.transactions.append(f"Deposited: Rs. {amount:.2f}")
        print(f"Deposited Rs. {amount:.2f}. Balance: Rs. {self.__balance:.2f}")

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            print("Insufficient funds or invalid amount (Overdraft protected).")
            return False
        self.__balance -= amount
        self.transactions.append(f"Withdrew: Rs. {amount:.2f}")
        print(f"Withdrew Rs. {amount:.2f}. Balance: Rs. {self.__balance:.2f}")
        return True

    def transfer(self, target_acc, amount):
        if self.withdraw(amount):
            target_acc.deposit(amount)
            self.transactions.append(f"Transferred Rs. {amount:.2f} to {target_acc._acc_no}")

    def show_info(self):
        print(f"Acc: {self._acc_no} | Holder: {self.holder} | Balance: Rs. {self.__balance:.2f} | Rate: {self.interest_rate}%")
        for t in self.transactions:
            print("  -", t)

accounts = {}

while True:
    print("\n--- Banking System Menu ---")
    print("1. Create Account  2. Deposit  3. Withdraw  4. Transfer")
    print("5. Update Interest Rate  6. View Account  0. Exit")
    ch = int(input("Choice: "))

    if ch == 0:
        break
    elif ch == 1:
        acc_no = input("Account No (5-12 digits): ")
        if not BankAccount.is_valid_acc_no(acc_no):
            print("Invalid account number.")
            continue
        name = input("Holder Name: ")
        bal = float(input("Initial Deposit: "))
        accounts[acc_no] = BankAccount(acc_no, name, bal)
        print(f"Account created! Total accounts: {BankAccount.total_accounts}")
    elif ch == 2:
        acc = accounts.get(input("Account No: "))
        if acc:
            acc.deposit(float(input("Amount: ")))
        else:
            print("Account not found.")
    elif ch == 3:
        acc = accounts.get(input("Account No: "))
        if acc:
            acc.withdraw(float(input("Amount: ")))
        else:
            print("Account not found.")
    elif ch == 4:
        src = accounts.get(input("From Acc No: "))
        dst = accounts.get(input("To Acc No: "))
        if src and dst:
            src.transfer(dst, float(input("Amount: ")))
        else:
            print("Invalid account(s).")
    elif ch == 5:
        BankAccount.update_interest_rate(float(input("New Interest Rate (%): ")))
        print("Interest rate updated.")
    elif ch == 6:
        acc = accounts.get(input("Account No: "))
        if acc:
            acc.show_info()
        else:
            print("Account not found.")
