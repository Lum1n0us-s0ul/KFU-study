def main():
    a = int(input('From '))
    b = int(input('To '))
    
    if a > b:
        print('Invalid: departure before arrival')
        return
    if a < 0 or a > 23 or b < 0 or b > 23:
        print('Invalid: hour outside 0-23')
        return
        
    total_hours = b - a
    paid_hours = total_hours - 1 if total_hours > 0 else 0
    
    if total_hours == 0:
        cost = 0
    elif total_hours <= 4:
        cost = paid_hours * 100
    else:
        cost = 300 + (total_hours - 4) * 150
        
    res = input('Resident? ')
    
    total = cost / 2 if res == 'yes' else cost
    
    print(f'Paid hours: {paid_hours}   Total: {int(total)}')


n = int(input())

for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    for j in range(2 * i - 1):
        print("*", end="")
    print()

for i in range(n - 1, 0, -1):
    for j in range(n - i):
        print(" ", end="")
    for j in range(2 * i - 1):
        print("*", end="")
    print()