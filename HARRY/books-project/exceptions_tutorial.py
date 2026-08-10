# --- Math and File Handling (your previous code) ---

x = int(input("Enter a number: "))
y = int(input("Enter another number: "))

print("Addition is:", x + y)
print("Subtraction is:", x - y)

# Division with exception handling
try:
    d = x / y
except ZeroDivisionError as ze:
    print("Division error occurred:", ze)
    d = -1

print("Division is:", d)

# File handling
file = None
try:
    file = open("example.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("Error: The file was not found")
finally:
    if file is not None:
        file.close()
        print("File closed.")

# --- Banking System ---

class InsufficientFunds(Exception):
    """Custom exception for low balance."""
    pass

balance = 0  # Initialize balance


def deposit(amount):
    global balance
    if amount <= 0:
        raise ValueError("Amount must be positive")
    balance += amount


def withdraw(amount):
    global balance
    if amount > balance:
        raise InsufficientFunds(f"Not enough funds. Current balance: {balance}")
    balance -= amount


# Testing the functions
try:
    deposit(10)
    deposit(7)
    deposit(-4)  # Will raise ValueError
except ValueError as ve:
    print("Deposit error:", ve)

try:
    withdraw(50)  # Will raise InsufficientFunds
except InsufficientFunds as ie:
    print("Withdraw error:", ie)

print("Final balance:", balance)
