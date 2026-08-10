monthly_sales = [42, 38, 33, 38, 40, 45]
month = ["jan", "feb", "mar", "apr", "mai", "jun"]

thresold = 35

for sales_amount in monthly_sales:
    if sales_amount < thresold:
        print(f"sales amount {sales_amount} is less then Thorsold in {month}")
        break
    else:
        print(f"sales amount {sales_amount} is greater then Thorsold in {month}")
