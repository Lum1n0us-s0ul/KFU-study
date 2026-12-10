import random

print("Task A1: Fizz")
for i in range(1, 21):
    if i % 3 == 0:
        print("Fizz")
    else:
        print(i)

print("\nTask A2: Sum of Squares")
n = int(input("Enter a number n: "))
loop_sum = 0
for i in range(1, n + 1):
    loop_sum += i ** 2
formula_sum = n * (n + 1) * (2 * n + 1) // 6
print(f"Loop sum: {loop_sum}")
print(f"Formula sum: {formula_sum}")
print(f"Do they match? {loop_sum == formula_sum}")

print("\nTask A3: Reverse a Word")
word = input("Enter a word: ")
reversed_word = ""
for i in range(len(word) - 1, -1, -1):
    reversed_word += word[i]
print("Reversed:", reversed_word)

print("\nTask A4: Count Letter")
sentence = input("Enter a sentence: ").lower()
chosen_letter = input("Enter a letter to count: ").lower()
count = 0
for char in sentence:
    if char == chosen_letter:
        count += 1
print(f"The letter '{chosen_letter}' appears {count} times.")

print("\nTask A5: Rectangles")
print("Solid Rectangle:")
for row in range(4):
    for col in range(6):
        print("#", end="")
    print()

print("\nHollow Rectangle:")
for row in range(4):
    for col in range(6):
        if row == 0 or row == 3 or col == 0 or col == 5:
            print("#", end="")
        else:
            print(" ", end="")
    print()

print("\nTask B1: Prime Test")
n = int(input("Enter a number n (n >= 2): "))
is_prime = True
for d in range(2, int(n**0.5)+1):
    if n % d == 0:
        print(f"Not prime. Found divisor: {d}")
        is_prime = False
        break
if is_prime:
    print("Prime")

print("\nTask B2: Palindrome")
word = input("Enter a word: ")
is_palindrome = True
for i in range(len(word) // 2):
    if word[i] != word[len(word) - 1 - i]:
        is_palindrome = False
        break
if is_palindrome:
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")

print("\nTask B3: Run-length Summary")
text = "aaabbccdddd"
if len(text) == 0:
    print("")
else:
    result = ""
    current_char = text[0]
    count = 1
    for i in range(1, len(text)):
        if text[i] == current_char:
            count += 1
        else:
            result += current_char + str(count) + " "
            current_char = text[i]
            count = 1
    result += current_char + str(count)
    print(result)

print("\nTask C1: Multiplication Quiz")
score = 0
print("Welcome to the Multiplication Quiz! (10 rounds)")
for round_num in range(1, 11):
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    answer = int(input(f"Round {round_num}: {num1} x {num2} = "))
    if answer == num1 * num2:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong. The answer was {num1 * num2}.")
print(f"\nQuiz Over! Your score is {score}/10")
print("Star bar:", "*" * score)