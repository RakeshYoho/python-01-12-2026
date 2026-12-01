class InsufficientFundsError(Exception):
    pass

class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(self.owner, "deposited", amount, "-> balance", self.balance)

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(
                f"Insufficient funds: balance {self.balance}, requested {amount}"
            )
        self.balance -= amount
        print(self.owner, "withdrew", amount, "-> balance", self.balance)

    def show(self):
        print(self.owner, "has balance", self.balance)

    def __str__(self):
        return f"Account owner: {self.owner}, balance: {self.balance}"


arun = Account("Arun", 1000)

try:
    arun.deposit(500)
    arun.withdraw(2000)
except InsufficientFundsError as e:
    print("Error:", e)
finally:
    print("Transaction finished")
