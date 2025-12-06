from expense_manager import ExpenseManager

manager = ExpenseManager()

num = int(input("How many people? "))
for i in range(num):
    name = input("Enter name: ")
    manager.add_person(name)

exp = int(input("How many expenses? "))
for i in range(exp):
    print("\nExpense", i+1)
    paid_by = input("Paid by: ")
    amount = float(input("Amount: "))
    parts = input("Participants : ")
    parts = parts.split(",")
    parts = [x.strip() for x in parts]
    manager.add_expense(paid_by, amount, parts)

manager.calculate()
manager.show_balances()
