# BLOCK A

# Task 1: Ends & Middle

word = input("Enter a word: ")

print("First and last letters:", word[0] + word[-1])
print("Middle:", word[1:-1])

if word == word[::-1]:
    print("Palindrome: True")
else:
    print("Palindrome: False")


# Task 2: snake_case

text = " Hello Big World "

result = text.strip().replace(" ", "_").lower()

print(result)


# Task 3: Date Format

date = input("Enter date (dd.mm.yyyy): ")

parts = date.split(".")

new_date = parts[2] + "-" + parts[1] + "-" + parts[0]

print(new_date)


# BLOCK B

# Task 4: Count Vowels and Reverse Words

sentence = input("Enter a sentence: ")

words = sentence.split()

vowels = "aeiouAEIOU"
count = 0

for word in words:
    if word[0] in vowels:
        count += 1

print("Words starting with vowels:", count)

reversed_sentence = " ".join(words[::-1])

print("Reversed sentence:", reversed_sentence)


# Task 5: Every Occurrence

text = input("Enter text: ")
sub = input("Enter substring: ")

start = 0
count = 0

while True:
    position = text.find(sub, start)

    if position == -1:
        break

    print("Position:", position)

    count += 1
    start = position + 1

print("Total occurrences:", count)


# BLOCK C

# Task 6: Clean the Record

record = input("Enter your record: ")

parts = record.split(";")

name = parts[0].strip().title()

email = parts[1].strip().lower()

if "@" in email and "." in email:
    email_valid = True
else:
    email_valid = False

phone = parts[2].strip()
phone = phone.replace(" ", "").replace("-", "")

digit_count = 0

for char in phone:
    if char.isdigit():
        digit_count += 1

print("Name:", name)
print("Email:", email)
print("Email valid:", email_valid)
print("Phone:", phone)
print("Digit count:", digit_count)

# BLOCK A

# Task 1: Ends & Middle

word = input("Enter a word: ")

print("First and last letters:", word[0] + word[-1])
print("Middle:", word[1:-1])

if word == word[::-1]:
    print("Palindrome: True")
else:
    print("Palindrome: False")


# Task 2: snake_case

text = " Hello Big World "

result = text.strip().replace(" ", "_").lower()

print(result)


# Task 3: Date Format

date = input("Enter date (dd.mm.yyyy): ")

parts = date.split(".")

new_date = parts[2] + "-" + parts[1] + "-" + parts[0]

print(new_date)


# BLOCK B

# Task 4: Count Vowels and Reverse Words

sentence = input("Enter a sentence: ")

words = sentence.split()

vowels = "aeiouAEIOU"
count = 0

for word in words:
    if word[0] in vowels:
        count += 1

print("Words starting with vowels:", count)

reversed_sentence = " ".join(words[::-1])

print("Reversed sentence:", reversed_sentence)


# Task 5: Every Occurrence

text = input("Enter text: ")
sub = input("Enter substring: ")

start = 0
count = 0

while True:
    position = text.find(sub, start)

    if position == -1:
        break

    print("Position:", position)

    count += 1
    start = position + 1

print("Total occurrences:", count)


# BLOCK C

# Task 6: Clean the Record

record = input("Enter your record: ")

parts = record.split(";")

name = parts[0].strip().title()

email = parts[1].strip().lower()

if "@" in email and "." in email:
    email_valid = True
else:
    email_valid = False

phone = parts[2].strip()
phone = phone.replace(" ", "").replace("-", "")

digit_count = 0

for char in phone:
    if char.isdigit():
        digit_count += 1

print("Name:", name)
print("Email:", email)
print("Email valid:", email_valid)
print("Phone:", phone)
print("Digit count:", digit_count)
