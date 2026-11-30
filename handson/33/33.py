class BankAccount:
    def __init__(self, account_holder, initial_balance):
        self.account_holder = account_holder
        self.balance = initial_balance 

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"\nDeposited: ₹{amount}")
            print(f"Current Balance: ₹{self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"\nWithdrew: ₹{amount}")
            print(f"Current Balance: ₹{self.balance}")
        else:
            print(f"\nWithdraw: ₹{amount}")
            print("Insufficient balance!")
            print(f"Current Balance: ₹{self.balance}")

    def display_balance(self):
        print(f"Account Holder: {self.account_holder}")
        print(f"Current Balance: ₹{self.balance}")


alice_account = BankAccount("Alice", 1000)
alice_account.display_balance()

alice_account.deposit(500)
alice_account.withdraw(300)
alice_account.withdraw(2000)