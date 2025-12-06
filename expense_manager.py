from person import Person
from expense import Expense

class ExpenseManager:
    def __init__(self):
        self.people = {}
        self.expenses = []

    def add_person(self, name):
        self.people[name] = Person(name)

    def add_expense(self, paid_by, amount, participants):
        new_expense = Expense(paid_by, amount, participants)
        self.expenses.append(new_expense)

    def calculate(self):
        for e in self.expenses:
            share = e.amount / len(e.participants)

            payer = self.people[e.paid_by]
            payer.add_balance(e.amount)

            for p in e.participants:
                person = self.people[p]
                person.add_balance(-share)

    def show_balances(self):
        print("Final Balances:")
        for name in self.people:
            p = self.people[name]
            print(name, ":", p.balance)
