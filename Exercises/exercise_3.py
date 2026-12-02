class BankAccount:
    def __init__(self, name: str, balance: int = 0):
        self.name = name
        self.balance = balance

    def deposit(self, amount: int) -> None:
        self.balance += amount

    def withdraw(self, amount: int) -> None:
        if self.balance - amount >= 0:
            self.balance -= amount
        else:
            print("You are withdrawing too much")

    def check_balance(self) -> int:
        return self.balance

    def display_info(self) -> None:
        print(f"Hello {self.name}, you have £{self.check_balance()} in your account.")

my_bank = BankAccount("Ben", 5)
my_bank.deposit(15)
my_bank.withdraw(5)
my_bank.display_info()