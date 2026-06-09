class BankAccount:
    def __init__(self, account_number, account_holder, balance=0):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
    def check_balance(self):
        print("\nName:", self.account_holder)
        print("Account Number:", self.account_number)
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposit successful")
        else:
            print("Invalid amount")
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful")
        else:
            print("Invalid amount or insufficient funds")
    def display_balance(self):
        print("Current Balance:", self.balance)
account_number = input("Enter Account Number: ")
account_holder = input("Enter Account Holder Name: ")
balance = float(input("Enter Initial Balance: "))
account = BankAccount(account_number, account_holder, balance)
while True:
    print("\n1. Check Account Details")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Display Balance")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        account.check_balance()

    elif choice == 2:
        amount = float(input("Enter deposit amount: "))
        account.deposit(amount)

    elif choice == 3:
        amount = float(input("Enter withdrawal amount: "))
        account.withdraw(amount)

    elif choice == 4:
        account.display_balance()

    elif choice == 5:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
