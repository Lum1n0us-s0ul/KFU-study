"""n = int(input())
print('', end = '    ')
for i in range(1,n+1): 
    print(i, end='     ')
for i in range(1,n+1): 
    print(end='\n')
    print(i, end='   ')
    for j in range(1,n+1):
        print(f'{i * j:3}' , end='   ')
        """
n = int(input())
for i in range(1,n+1): 
    print('*'*i)
for i in range(n,0,-1): 
    print('*'*i)
    


n = int(input())
for i in range(1,n+1): 
    print(' ' * int((n-i)), '*' * (2*i-1), ' ' * int((n-i)) )



'''

n  = int(input())
for i in range(1,n+1): 
    if i == 1 or i == n: 
        print('*'*n)
    else:
        print('*', ' '*(n-2), '*')'''