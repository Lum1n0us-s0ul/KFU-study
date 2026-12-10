for i in range(1,11): 
    for j in range(1,11):
        print(f'{i} * {j} = {i*j}') 

n = int(input())
sum =0 
print('___________-')


for i in range(0,n):
    sum += i 
    print(sum)

n = int(input())

kol=0
print('___________-')


sum=0
while n!=0: 
    kol +=1
    sum+=n%10
    n//=10
print(kol)

n = int(input())

print('___________-')


while n!=0: 
    print(n)
    n-=1