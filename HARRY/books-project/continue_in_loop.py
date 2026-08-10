
products = ["iphone","ipad","macbook"]
regions = ["usa","china", "india"]
revenue = [20, 23, 45, 18, 12, 12, 9, 5]

i = 0
for product in products:
    for region in regions:
        rev = revenue[i]
        i = i + 1
        print(f"Product {product} and region {region} revenue:{rev}")

for i in range(5):
    print(i)
else:
    print("for loop tarminatd")
