import random

print("--- Task 7.5 ---")
tries = 0
while tries < 3:
    age_str = input("Enter age (0-120): ")
    
    if age_str.isdigit() and 0 <= int(age_str) <= 120:
        print(f"Valid age entered: {age_str}")
        break
    else:
        print("Try again")
        tries += 1
else:
    print("Giving up")

print("\n--- Task 7.6 ---")
total = 0
while True:
    choice = input("Menu: [1] Add, [2] Show, [3] Reset, [0] Exit: ")
    
    if choice == '1':
        num_str = input("Enter number to add: ")
        if num_str.lstrip('-').replace('.', '', 1).isdigit():
            total += float(num_str)
        else:
            print("Invalid number.")
    elif choice == '2':
        print(f"Total: {total}")
    elif choice == '3':
        total = 0
        print("Total reset.")
    elif choice == '0':
        break
    else:
        print("Unknown option")

print("\n--- Task 7.7 ---")
secret = random.randint(1, 100)
tries = 0
print("I'm thinking of a number between 1 and 100.")

while True:
    guess_str = input("Enter your guess: ")
    
    if guess_str.lstrip('-').isdigit():
        guess = int(guess_str)
    else:
        print("Invalid input. Please enter a number.")
        continue

    if guess < 1 or guess > 100:
        print("Out of range (1-100). Try again.")
        continue
        
    tries += 1
    if guess == secret:
        print(f"Correct! You guessed it in {tries} tries.")
        break
    elif guess < secret:
        print("Higher")
    else:
        print("Lower")

print('_________________')
balance = 1000
operations = 0

pin_tries = 0
while pin_tries < 3:
    pin = input("PIN: ")
    if pin == "1234":
        print("Welcome!")
        break
    pin_tries += 1
    if pin_tries == 3:
        print("Card blocked")
        exit()
    print(f"Wrong PIN, {3 - pin_tries} tries left")

while True:
    choice = input("> ")
    if choice == '1':
        operations += 1
        print(f"Balance: {balance}")
    elif choice == '2':
        operations += 1
        amount_str = input("Amount: ")
        if not amount_str.isdigit():
            print("Invalid amount")
            continue
        amount = int(amount_str)
        if amount > 500:
            print("Max 500 per withdrawal")
            continue
        if amount % 100 != 0:
            print("Multiples of 100 only")
            continue
        if amount > balance:
            print("Insufficient funds")
            continue
        balance -= amount
        print(f"Dispensed {amount}. Balance: {balance}")
    elif choice == '3':
        operations += 1
        amount_str = input("Amount: ")
        amount = int(amount_str)
        balance += amount
        print(f"Deposited {amount}. Balance: {balance}")
    elif choice == '0':
        print(f"Bye. {operations} operations, final balance {balance}")
        break
    else:
        print("Unknown option")