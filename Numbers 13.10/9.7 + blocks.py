import random

secret = random.randint(1, 100)
tries = 0
while tries < 7:
    guess = int(input('Your guess: '))
    if guess < 1 or guess > 100:
        print('1-100 only')
        continue
    tries += 1
    if guess == secret:
        print(f'Correct in {tries} tries!')
        break
    elif guess < secret:
        print('higher')
    else:
        print('lower')
if guess != secret:
    print(f'You lost, it was {secret}')

for i in range(1, 6):
    print(i, end='\t')
print()
for i in range(1, 6):
    for j in range(1, 6):
        print(i * j, end='\t')
    print()

k = int(input('Rows: '))
for i in range(1, k + 1):
    for j in range(1, i + 1):
        print(j, end=' ')
    print()

while True:
    n = int(input('Number (0 to stop): '))
    if n == 0:
        break
    found = 0
    for d in range(2, n):
        if n % d == 0:
            found = d
            break
    if found == 0 and n > 1:
        print(n, 'is prime')
    else:
        print(n, 'is not prime - divisible by', found)

def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n**0.5) + 1):
        if n % d == 0:
            return False
    return True

for i in range(3, 100):
    if is_prime(i) and is_prime(i + 2):
        print(f'({i}, {i + 2})')

k = int(input('Rows: '))
for i in range(1, k + 1):
    row = ''
    for j in range(1, i + 1):
        row += str(j)
    for j in range(i - 1, 0, -1):
        row += str(j)
    print(row.center(k * 2 - 1))

drawn = []
while len(drawn) < 3:
    num = random.randint(1, 10)
    if num not in drawn:
        drawn.append(num)

guesses = []
for i in range(3):
    guesses.append(int(input('Guess a number 1-10: ')))

matches = 0
for g in guesses:
    if g in drawn:
        matches += 1

print('Drawn numbers:', drawn)
print('Matches:', matches)

word = 'python'
guessed = []
while True:
    display = ''
    for letter in word:
        if letter in guessed:
            display += letter + ' '
        else:
            display += '_ '
    print(display)
    if '_' not in display:
        print('You won!')
        break
    guess = input('Guess a letter: ')
    if guess in guessed:
        print('Already guessed')
    else:
        guessed.append(guess)
        if guess not in word:
            print('Wrong!')