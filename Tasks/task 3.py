a = 17 
b = 5 
print('a+b=' + str(a+b))
print('a-b=' + str(a-b))
print('a*b=' + str(a*b))
print('a/b=' + str(a/b))
print('a//b=' + str(a//b))
print('a%b=' + str(a%b))


time = int(input())
h = time//3600
time = time - 3600*h
m = time //60 
time = time - m*60
sec = time 
print(f'{h} hours, {m} minutes, {sec} seconds ')

integer = int(input())

print(f'the last digit is {integer%10}, the remainder is {integer%2}')