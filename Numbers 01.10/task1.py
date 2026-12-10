for i in range(1,11): 
    for j in range(1,11):
        print(f'{i} * {j} = {i*j}') 
print('___________-')

n = int(input())
sum =0 


for i in range(0,n):
    sum += i 
    print(sum)
print('___________-')

n = int(input())

kol=0


sum=0
while n!=0: 
    kol +=1
    sum+=n%10
    n//=10
print(kol,sum)
print('___________-')

n = int(input())



while n!=0: 
    print(n)
    n-=1