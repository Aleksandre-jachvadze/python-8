class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0.0

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"{amount} deposited. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount
            print(f"{amount} withdrawn. New balance: {self.balance}")

    def show_balance(self):
        print(f"{self.owner}'s account balance: {self.balance}")


class SavingsAccount(BankAccount):
    def __init__(self, owner, interest_rate):
        super().__init__(owner)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.balance * (self.interest_rate / 100)
        self.balance += interest
        print(f"Interest of {interest} applied. New balance: {self.balance}")


class CheckingAccount(BankAccount):
    def __init__(self, owner, transaction_fee):
        super().__init__(owner)
        self.transaction_fee = transaction_fee

    def withdraw(self, amount):
        total = amount + self.transaction_fee
        if total > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= total
            print(f"{amount} withdrawn with fee {self.transaction_fee}. New balance: {self.balance}")


def main():
    accounts = {}

    while True:
        print("\n--- Bank Menu ---")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Show Balance")
        print("5. Apply Interest (Savings Account only)")
        print("6. Exit")

        choice = input("Enter choice (1-6): ")

        if choice == "1":
            owner = input("Enter owner's name: ")
            print("Account type: 1-Basic, 2-Savings, 3-Checking")
            acc_type = input("Choose account type (1-3): ")

            if acc_type == "1":
                accounts[owner] = BankAccount(owner)
            elif acc_type == "2":
                rate = float(input("Enter interest rate (%): "))
                accounts[owner] = SavingsAccount(owner, rate)
            elif acc_type == "3":
                fee = float(input("Enter transaction fee: "))
                accounts[owner] = CheckingAccount(owner, fee)
            else:
                print("Invalid account type.")
                continue

            print(f"Account for {owner} created successfully.")

        elif choice == "2":
            owner = input("Enter owner's name: ")
            if owner in accounts:
                amount = float(input("Enter amount to deposit: "))
                accounts[owner].deposit(amount)
            else:
                print("Account not found.")

        elif choice == "3":
            owner = input("Enter owner's name: ")
            if owner in accounts:
                amount = float(input("Enter amount to withdraw: "))
                accounts[owner].withdraw(amount)
            else:
                print("Account not found.")

        elif choice == "4":
            owner = input("Enter owner's name: ")
            if owner in accounts:
                accounts[owner].show_balance()
            else:
                print("Account not found.")

        elif choice == "5":
            owner = input("Enter owner's name: ")
            if owner in accounts:
                acc = accounts[owner]
                if isinstance(acc, SavingsAccount):
                    acc.apply_interest()
                else:
                    print("This is not a savings account.")
            else:
                print("Account not found.")

        elif choice == "6":
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Enter a number between 1-6.")


if __name__ == "__main__":
    main()
