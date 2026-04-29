import uuid
from datetime import datetime

class Account:
    def __init__(self, owner, balance=0.0, account_id=None):
        # Если ID не передан (при создании нового), генерируем его
        self.account_id = account_id or str(uuid.uuid4())[:8]
        self.owner = owner
        self.balance = balance
        self.account_type = "Base"

    def to_dict(self):
        return {
            "account_id": self.account_id,
            "owner": self.owner,
            "balance": self.balance,
            "account_type": self.account_type
        }

class CheckingAccount(Account):
    def __init__(self, owner, balance=0.0, account_id=None):
        super().__init__(owner, balance, account_id)
        self.account_type = "Checking"

class SavingsAccount(Account):
    def __init__(self, owner, balance=0.0, account_id=None, interest_rate=0.02):
        super().__init__(owner, balance, account_id)
        self.account_type = "Savings"
        self.interest_rate = interest_rate

class CreditAccount(Account):
    def __init__(self, owner, balance=0.0, account_id=None):
        super().__init__(owner, balance, account_id)
        self.account_type = "Credit"

class Transaction:
    def __init__(self, from_id, to_id, amount, trans_type):
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.from_id = from_id
        self.to_id = to_id
        self.amount = amount
        self.trans_type = trans_type

    def to_dict(self):
        return self.__dict__