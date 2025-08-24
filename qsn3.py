class BankAccount:
    def __init__(self, account_holder, account_number, balance=0.0):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount:.2f}")
        else:
            print("Deposit amount must be positive.")
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance!")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        else:
            self.balance -= amount
            print(f"Withdrew: {amount:.2f}")
    def show_balance(self):
        print(f"Current Balance: {self.balance:.2f}")
account1 = BankAccount("Alice Johnson", "123456789", 1000.0)
account1.show_balance()
account1.deposit(500)
account1.withdraw(300)
account1.show_balance()
