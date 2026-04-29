from models import CheckingAccount, SavingsAccount, CreditAccount, Transaction
from views import BankView
import storage
from utils import TransactionHistoryQueue

class BankController:
    def __init__(self):
        self.view = BankView()
        self.history = TransactionHistoryQueue()
        self.accounts = []
        self.load_data()

    def create_account(self):
        try:
            owner, acc_type, balance = self.view.get_account_data()
            acc_type = acc_type.lower()
            
            if acc_type == "savings":
                new_acc = SavingsAccount(owner, balance)
            elif acc_type == "credit":
                new_acc = CreditAccount(owner, balance)
            else:
                new_acc = CheckingAccount(owner, balance)
            
            self.accounts.append(new_acc)
            self.view.show_message(f"Account created! ID: {new_acc.account_id}")
        except ValueError:
            self.view.show_message("Error: Invalid input data.")

    def make_transfer(self):
        from_id = input("Enter sender ID: ")
        to_id = input("Enter receiver ID: ")
        try:
            amount = float(input("Enter amount: "))
            
            # Ищем отправителя и получателя в списке объектов
            sender = next((a for a in self.accounts if a.account_id == from_id), None)
            receiver = next((a for a in self.accounts if a.account_id == to_id), None)

            if sender and receiver:
                if sender.balance >= amount:
                    sender.balance -= amount
                    receiver.balance += amount
                    
                    # Создаем транзакцию и добавляем в очередь
                    trans = Transaction(from_id, to_id, amount, "Transfer")
                    self.history.add_transaction(trans.to_dict())
                    self.view.show_message("Transfer successful!")
                else:
                    self.view.show_message("Insufficient funds!")
            else:
                self.view.show_message("Account not found!")
        except ValueError:
            self.view.show_message("Error: Amount must be a number.")

    def show_transaction_history(self):
        logs = self.history.get_all()
        if not logs:
            self.view.show_message("No transactions found.")
            return
        
        print("\n--- Transaction History ---")
        for log in logs:
            print(f"[{log['timestamp']}] {log['from_id']} -> {log['to_id']}: ${log['amount']} ({log['trans_type']})")

    def save_and_exit(self):
        # Используем функцию save_data из твоего storage.py
        storage.save_data(self.accounts) 
        # Дополнительно можно сохранять историю в отдельный файл, если нужно
        self.view.show_message("Data saved. Goodbye!")

    def load_data(self):
        # Используем функцию load_data из твоего storage.py
        raw_data = storage.load_data()
        for item in raw_data:
            # Восстанавливаем объекты из словарей
            if item['account_type'] == "Savings":
                acc = SavingsAccount(item['owner'], item['balance'], item['account_id'])
            elif item['account_type'] == "Credit":
                acc = CreditAccount(item['owner'], item['balance'], item['account_id'])
            else:
                acc = CheckingAccount(item['owner'], item['balance'], item['account_id'])
            self.accounts.append(acc)