expenses = [1000, 2500, 400, 300]
total_expense= 0


for i, expense in enumerate(expenses):
    print(f"mouth {i+1}, Expense: {expense}")
    total_expense += expense

print("Total expenses:",total_expense)
