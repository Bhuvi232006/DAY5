class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Not enough balance")

    def show_balance(self):
        print(self.balance)


acc = BankAccount(input("Owner: "), float(input("Start balance: ")))
acc.deposit(float(input("Deposit: ")))
acc.withdraw(float(input("Withdraw: ")))
acc.show_balance()
withdraw_amt = float(input("Enter withdrawal amount: "))
acc.withdraw(withdraw_amt)

acc.show_balance()



