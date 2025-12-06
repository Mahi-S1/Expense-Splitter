class Person:
    def __init__(self, name):
        self.name = name
        self.balance = 0

    def add_balance(self, amount):
        self.balance = self.balance + amount
