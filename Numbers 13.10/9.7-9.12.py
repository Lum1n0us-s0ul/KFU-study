n = int(input('Number: '))
found = 0
for d in range(2, n):
    if n % d == 0:
        found = d
        break
if found == 0:
    print(n, 'is prime')
else:
    print(n, 'is not prime - divisible by', found)

N = int(input('N: '))
count = 0
for num in range(2, N + 1):
    found = 0
    for d in range(2, num):
        if num % d == 0:
            found = d
            break
    if found == 0:
        print(num, end=' ')
        count += 1
print()
print('Total:', count)

n = int(input('Number: '))
d = 2
while n > 1:
    if n % d == 0:
        print(d, end=' ')
        n //= d
    else:
        d += 1
print()

import random
games = 0
best = 1000
while True:
    games += 1
    secret = random.randint(1, 100)
    tries = 0
    while tries < 7:
        guess = int(input('Your guess: '))
        if guess < 1 or guess > 100:
            print('Out of range')
            continue
        tries += 1
        if guess == secret:
            print('correct')
            if tries < best:
                best = tries
            break
        elif guess < secret:
            print('higher')
        else:
            print('lower')
    else:
        print('You lost, it was', secret)
    play_again = input('Play again? (y/n): ')
    if play_again == 'n':
        break
print(f'Best: {best} tries in {games} games')

low = 1
high = 100
tries = 0
while True:
    guess = (low + high) // 2
    tries += 1
    ans = input(f'Is it {guess}? ')
    if ans == 'y':
        print(f'Got it in {tries} tries')
        break
    elif ans == 'h':
        low = guess + 1
    elif ans == 'l':
        high = guess - 1