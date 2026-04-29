from collections import deque

class TransactionHistoryQueue:
    def __init__(self, max_size=100):
        self.queue = deque(maxlen=max_size)

    def add_transaction(self, transaction):
        self.queue.append(transaction)

    def get_all(self):
        return list(self.queue)