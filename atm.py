# ATM System with Specific Users Only (PyCharm-compatible version)

class ATM:
    def __init__(self):
        # Predefined users: username -> {pin, balance}
        self.users = {
            "haleem": {"pin": "1234", "balance": 1000.0},
            "ridwan": {"pin": "5678", "balance": 2000.0},
            "imam":   {"pin": "4321", "balance": 1500.0}
        }
        self.current_user = None

    # Authenticate user
    def login(self):
        print("\n===== LOGIN =====")
        username = input("Enter your username: ").lower().strip()

        if username not in self.users:
            print("❌ User not found. Access denied.\n")
            return False

        # NOTE: Using input instead of getpass for PyCharm
        pin = input("Enter your 4-digit PIN: ").strip()

        if pin == self.users[username]["pin"]:
            self.current_user = username
            print(f"\n✅ Welcome, {username.capitalize()}!\n")
            return True
        else:
            print("❌ Incorrect PIN.\n")
            return False

    # Display user menu
    def user_menu(self):
        while True:
            print("------ ATM MENU ------")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Logout")

            choice = input("Select option (1-4): ").strip()

            if choice == "1":
                self.check_balance()
            elif choice == "2":
                self.deposit()
            elif choice == "3":
                self.withdraw()
            elif choice == "4":
                print(f"\n👋 Goodbye, {self.current_user.capitalize()}!\n")
                self.current_user = None
                break
            else:
                print("❌ Invalid choice. Try again.\n")

    # Balance check
    def check_balance(self):
        balance = self.users[self.current_user]["balance"]
        print(f"💰 Your balance: ₦{balance:.2f}\n")

    # Deposit money
    def deposit(self):
        try:
            amount = float(input("Enter amount to deposit: ₦"))
            if amount <= 0:
                print("❌ Amount must be positive.\n")
                return
            self.users[self.current_user]["balance"] += amount
            print(f"✅ Deposited ₦{amount:.2f}. New balance: ₦{self.users[self.current_user]['balance']:.2f}\n")
        except ValueError:
            print("❌ Invalid amount.\n")

    # Withdraw money
    def withdraw(self):
        try:
            amount = float(input("Enter amount to withdraw: ₦"))
            balance = self.users[self.current_user]["balance"]

            if amount <= 0:
                print("❌ Amount must be positive.\n")
            elif amount > balance:
                print("❌ Insufficient funds.\n")
            else:
                self.users[self.current_user]["balance"] -= amount
                print(f"✅ Withdrew ₦{amount:.2f}. New balance: ₦{self.users[self.current_user]['balance']:.2f}\n")
        except ValueError:
            print("❌ Invalid amount.\n")

    # Main menu
    def main(self):
        while True:
            print("====== ATM SYSTEM ======")
            print("1. Login")
            print("2. Exit")

            choice = input("Enter choice (1 or 2): ").strip()

            if choice == "1":
                if self.login():
                    self.user_menu()
            elif choice == "2":
                print("\nThank you for using our ATM. Goodbye! 👋")
                break
            else:
                print("❌ Invalid choice. Try again.\n")


# Run the program
if __name__ == "__main__":
    atm = ATM()
    atm.main()