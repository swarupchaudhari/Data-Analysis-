def find_total(expenses):
    total = 0
    for expense in expenses:
        total += expense

    return total

expenses_sergey = [30, 45, 70, 90]
expenses_sundar = [40, 23, 10, 85]

total_expenses_sergey = find_total(expenses_sergey)
print(total_expenses_sergey)
total_expenses_sundar = find_total(expenses_sundar)
print(total_expenses_sundar)

total_expenses_sergey = 0
for expense in expenses_sergey:
    total_expenses_sergey += expense

print("total surgey's", total_expenses_sergey)