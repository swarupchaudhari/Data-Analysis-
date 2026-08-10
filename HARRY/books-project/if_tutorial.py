from pandas.io.clipboard import paste

indian = ["samosa", "daal", "saosa"]
chinese = ["egg role", "pot sticker", "fried rice"]
italian = ["pizza", "paste", "risotto"]

dish = input("enter a dish")

if dish in indian:
    print(f"{dish} in indian ")
elif dish in chinese:
    print(f"{dish} in chinese ")
elif dish in italian:
    print(f"{dish} in italian ")
else:
    print("I don't know which cusine is this")