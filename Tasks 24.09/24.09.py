"""a  = int(input())
if a%2==0:
    print('even')
else: print('odd')

if a>0:
    print('Positive')
elif a<0: 
    print('Negative')
else: print('zero')
print('______________')

a = int(input())
b = int(input())
c = int(input())
if a>b and a>c: 
    print(f'max a')
elif b>a and b>c: 
    print(f'max b')
else:     print(f'max c')







print('_____________')

score = int(input())
if score >=90: 
    print('A')
elif score >=75: 
    print('B')
elif score >= 60: 
    print('C')
else: print('F')

print('______________')

year = int(input())
if (year%4==0 and not year%100==0) or (year%400==0):
    print(f'{year} is a leap year')
else: print(f'{year} is not a leap year')

age =int(input('Show ur id'))
if age>=18: 
    print('welcome')
else: print('sorry, not today')
"""


n = input()
if n == n[::-1]:
    print('polyndrome')