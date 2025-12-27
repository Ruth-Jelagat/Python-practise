import os

# =========================
# BankAccount Class
# =========================
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive!")
            return
        self.balance += amount
        print(f"${amount} deposited successfully!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be positive!")
            return
        if amount > self.balance:
            print("Insufficient funds!")
        else:
            self.balance -= amount
            print(f"${amount} withdrawn successfully!")

    def display(self):
        print(f"Account Owner: {self.owner}, Balance: ${self.balance}")


# =========================
# BankSystem Class
# =========================
class BankSystem:
    def __init__(self):
        self.accounts = []
        self.load_accounts()

    def add_account(self):
        owner = input("Enter account owner's name: ")
        if self.find_account(owner):
            print("Account already exists!")
            return
        account = BankAccount(owner)
        self.accounts.append(account)
        print(f"Account for {owner} created successfully!")

    def find_account(self, owner):
        for acc in self.accounts:
            if acc.owner.lower() == owner.lower():
                return acc
        return None

    def deposit_to_account(self):
        owner = input("Enter account owner's name: ")
        account = self.find_account(owner)
        if account:
            try:
                amount = float(input("Enter amount to deposit: "))
                account.deposit(amount)
            except ValueError:
                print("Please enter a valid number!")
        else:
            print("Account not found!")

    def withdraw_from_account(self):
        owner = input("Enter account owner's name: ")
        account = self.find_account(owner)
        if account:
            try:
                amount = float(input("Enter amount to withdraw: "))
                account.withdraw(amount)
            except ValueError:
                print("Please enter a valid number!")
        else:
            print("Account not found!")

    def view_accounts(self):
        if not self.accounts:
            print("No accounts yet!")
            return
        for acc in self.accounts:
            acc.display()

    def delete_account(self):
        owner = input("Enter account owner's name to delete: ")
        account = self.find_account(owner)
        if account:
            self.accounts.remove(account)
            print(f"Account {owner} deleted successfully!")
        else:
            print("Account not found!")

    def save_accounts(self, filename="accounts.txt"):
        with open(filename, "w") as file:
            for acc in self.accounts:
                file.write(f"{acc.owner},{acc.balance}\n")

    def load_accounts(self, filename="accounts.txt"):
        if not os.path.exists(filename):
            return
        with open(filename, "r") as file:
            for line in file:
                owner, balance = line.strip().split(",")
                acc = BankAccount(owner, float(balance))
                self.accounts.append(acc)

    def run(self):
        while True:
            print("\n=== Bank System Menu ===")
            print("1. Create Account")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. View All Accounts")
            print("5. Delete Account")
            print("6. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.add_account()
            elif choice == "2":
                self.deposit_to_account()
            elif choice == "3":
                self.withdraw_from_account()
            elif choice == "4":
                self.view_accounts()
            elif choice == "5":
                self.delete_account()
            elif choice == "6":
                self.save_accounts()
                print("Goodbye! Accounts saved.")
                break
            else:
                print("Invalid option, try again.")


# =========================
# Main Program
# =========================
if __name__ == "__main__":
    system = BankSystem()
    system.run()
