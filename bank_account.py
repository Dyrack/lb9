class BankAccount:

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

    def transfer(self, other_account, amount: float):
        self.withdraw(amount)
        other_account.deposit(amount)

    def calculate_commission(self, percent: float) -> float:
        if percent < 0:
            raise ValueError("Percent cannot be negative")
        return self.balance * percent / 100