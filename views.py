class BankView:
    @staticmethod
    def show_menu():
        print("\n--- BANK ACCOUNT SYSTEM ---")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer")
        print("5. Show History")
        print("6. Exit")
        return input("Select an option: ")

    @staticmethod
    def get_account_data():
        owner = input("Enter owner name: ")
        acc_type = input("Type (Checking/Savings/Credit): ")
        balance = float(input("Initial balance: "))
        return owner, acc_type, balance

    @staticmethod
    def show_message(message):
        print(f">>> {message}")