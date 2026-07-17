from dataclasses import dataclass


def square_all(values):
    return [value * value for value in values]


@dataclass
class Account:
    balance: int = 0

    def deposit(self, amount):
        if amount < 0:
            raise ValueError("amount must be non-negative")
        self.balance += amount


account = Account()
account.deposit(25)
print(square_all([1, 2, 3]))
print(account.balance)
