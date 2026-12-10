"""text = input("Task 8.5 - Enter a sentence: ")

vowels = 0
consonants = 0
digits = 0
spaces = 0

for ch in text.lower():
    if ch in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1
    elif ch == " ":
        spaces += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Spaces:", spaces)
print("-" * 20)

password = input("Task 8.6 - Enter a password: ")

has_upper = False
has_digit = False
has_symbol = False

for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.isdigit():
        has_digit = True
    elif not ch.isalpha() and not ch.isdigit() and ch != " ":
        has_symbol = True

score = has_upper + has_digit + has_symbol

if score == 3 and len(password) >= 8:
    print("Strong")
elif score == 2:
    print("Medium")
else:
    print("Weak")
print("-" * 20)

word = input("Task 8.7 - Enter a word in lowercase letters: ")
shift = int(input("Enter a shift (1-25): "))

result = ""

for ch in word:
    if 'a' <= ch <= 'z':
        new_char = chr((ord(ch) - 97 + shift) % 26 + 97)
        result += new_char
    else:
        result += ch

print("Shifted word:", result)
print("-" * 20)
"""
text = input("Enter a line of text: ")

total_chars = len(text)
letters = 0
digits = 0
others = 0
spaces = 0

longest_word = ""
current_word = ""

for ch in text:
    if ch.isalpha():
        letters += 1
        current_word += ch
    elif ch.isdigit():
        digits += 1
        current_word += ch
    elif ch == " ":
        spaces += 1
        if len(current_word) > len(longest_word):
            longest_word = current_word
        current_word = ""
    else:
        others += 1
        current_word += ch

if len(current_word) > len(longest_word):
    longest_word = current_word

num_words = spaces + 1

print("Total characters:", total_chars)
print("Letters:", letters)
print("Digits:", digits)
print("Other:", others)
print("Number of words:", num_words)
print("Longest word:", longest_word)
print("Longest word length:", len(longest_word))

print("Vowel histogram:")
for v in "aeiou":
    count = 0
    for ch in text.lower():
        if ch == v:
            count += 1
    print(v + ": " + "*" * count)