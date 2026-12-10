print("Task A1: Even numbers 2 to 50")
for i in range(2, 51, 2):
    print(i, end=" ")
print()

print("\nTask A2: Factorial")
n = int(input("Enter a number: "))
if n < 0:
    print("Reject: n < 0")
else:
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    print("Factorial is", fact)

print("\nTask A3: Reverse a whole number")
num = int(input("Enter a whole number: "))
rev = 0
while num > 0:
    digit = num % 10
    rev = (rev * 10) + digit
    num = num // 10
print("Reversed number:", rev)

print("\nTask A4: Squares below 500")
n = 1
count = 0
while (n * n) < 500:
    print(n * n, end=" ")
    n = n + 1
    count = count + 1
print("\nTotal count:", count)

print("\nTask A5: Count and Largest")
count = 0
largest = 0
while True:
    num = int(input("Enter a number (negative to stop): "))
    if num < 0:
        break
    count = count + 1
    if count == 1 or num > largest:
        largest = num
print("Total numbers entered:", count)
print("Largest number:", largest)

print("\nTask B1: Savings Goal")
deposit = float(input("Enter monthly deposit amount: "))
rate = float(input("Enter annual interest rate: "))
target = float(input("Enter target balance: "))
balance = 0.0
months = 0
while balance < target:
    balance = balance + deposit
    interest = (balance * rate) / 100 / 12
    balance = balance + interest
    months = months + 1
print("Months needed:", months)
print("Final balance:", balance)

print("\nTask B2: Collatz")
n = 27
steps = 0
print("Starting at", n)
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    steps = steps + 1
print("Total steps taken:", steps)

print("\nTask B3: Password Gate")
stored_password = "python123"
tries = 0
while tries < 5:
    pw = input("Enter password: ")
    if pw == stored_password:
        print("Access granted")
        break
    else:
        tries = tries + 1
        print("Wrong password. Tries left:", 5 - tries)
if tries == 5:
    print("Locked out!")

print("\nTask C1: Vending Machine")
print("Items available:")
print("1 - Chips: $15")
print("2 - Soda: $20")
print("3 - Candy: $5")
while True:
    choice = input("Enter item number (1/2/3) or 'exit': ")
    if choice == "exit":
        print("Vending machine shutting down.")
        break
    if choice == "1":
        price = 15
        item = "Chips"
    elif choice == "2":
        price = 20
        item = "Soda"
    elif choice == "3":
        price = 5
        item = "Candy"
    else:
        print("Invalid item selection.")
        continue
    money = 0
    while money < price:
        print("Price is", price, "| Currently inserted:", money)
        coin = int(input("Insert coin (1/2/5/10): "))
        if coin == 1 or coin == 2 or coin == 5 or coin == 10:
            money = money + coin
        else:
            print("Invalid coin. Only 1, 2, 5, or 10 allowed.")
    change = money - price
    print("Dispensed:", item)
    if change > 0:
        print("Change returned:", change)
    print()

print("\nTask C2: Loop Bug Hunt (Fixed Versions)")
print("1. Fixed missing increment:")
i = 0
while i < 5:
    print(i, end=" ")
    i = i + 1
print()

print("2. Fixed missing break condition:")
count = 0
while True:
    print("Looping...", count, end=" ")
    count = count + 1
    if count >= 3:
        break
print()

print("3. Fixed incorrect condition direction:")
i = 5
while i > 0:
    print(i, end=" ")
    i = i - 1
print()

