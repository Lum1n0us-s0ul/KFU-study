#9
"""n = int(input())
a = input().split()
a = [int(x) for x in a]
arr = input().split()
arr = [int(x) for x in arr]
i,x,y = arr[0], arr[1], arr[2]

b = a
c = a.copy()
b[i] = x 
b.append(y)
print(a)
print(c)
print(a is b)
"""
#10
"""n = int(input())
a = [int(x) for x in input().split()]
a1 = [x**2 for x in a if x%2==0 and x > 0]
print(a1)"""
#11
"""n = int(input())
arr = [int(x) for x in input().split()]
a0 = [x if x>0 else 0 for x in arr]
print(a0)
sett = []
for x in a0:
    if x not in sett and x !=0:
        sett.append(x)
#sett = [for x in a0 if (x!=0 and x not in sett)]
print(sett)
print(sorted(sett))
print(arr)"""
#18
"""n = int(input())
arr = [int(x) for x in input().split()]
x = int(input())
a = [i for i in arr if i!= x]
print(a)
"""
#19
"""n = int(input())
maxi = -111
arr = [int(x) for x in input().split()]
arrnow = [arr[0]]
maxiarr = []

for i in range(1,len(arr)): 
    if arr[i]>arr[i-1]:
        arrnow.append(arr[i])
    else: 
        if len(arrnow) > maxi:
            maxiarr = arrnow
            maxi = len(arrnow)
            arrnow = [arr[i]]
print(maxiarr)"""
#20
"""n = int(input())
k =1
arr = [int(x) for x in input().split()]
a = [arr[0]] 
arrk = []
for i in range(1, len(arr)): 
    if arr[i] == arr[i-1]: 
        k+=1
    else: 
        a.append(arr[i])
        arrk.append(k)
        k=1
arrk.append(k)
print(a)
print(arrk)"""
#21 """
"""n= int(input())
arr = [int(x) for x in input().split()]
apol = []
aotr = []
a0  = []
for i in arr: 
    if i == 0: 
        a0.append(i)
    if i<0:
        aotr.append(i)
    if i>0:
        apol.append(i)
print(aotr + a0 + apol)"""
#22 
a = input().split()
n = int(a[0])
k = int(a[1])
kol = 1
arr = [int(x) for x in input().split()]
arrsort = sorted(arr, reverse=True)
arrtotal = [arrsort[0]]
for i in range(1, len(arr)):
    if arrsort[i] not in arrtotal: 
        arrtotal.append(arrsort[i])
        kol+=1
    if kol == k: 
        break

print(arrtotal)
#23
"""arr = [int(x) for x in input().split()]
n = arr[0]
k = arr[1]
circle = [int(x) for x in range(1, n)]
while len(circle) != 1: 
    mas = []
    for i in range(0, len(circle) , k): 
        mas.append(i)
    print(mas)
    print(circle)
    for i in mas: 
        circle.pop(circle.index(i))
print(circle[0])
"""
#####################################HW#########################
##12
"""n= int(input())
arr = [int(x) for x in input().split()]
print(min(arr), max(arr), sum(arr))
"""
#13
"""n= int(input())
arr = [int(x) for x in input().split()]
print([x if x > 0 else 0 for x in arr])"""
#14
"""n= int(input())
arr = [int(x) for x in input().split()]
a = [int(x) for x in input().split()]
newarr = []
l, r  = a[0], a[1]
for i in range(len(arr)):
    if not (l<=i<=r-1): 
        newarr.append(arr[i])
print(newarr)"""
#15
"""n= int(input())
arr = [x for x in input().split()]
print([x for x in arr if len(x)>=5])"""
#16
n= input()
arr1 = [int(x) for x in input().split()]
arr2 = [int(x) for x in input().split()]
newarr = [] 
i=0
j=0
while i < len(arr1) and j<len(arr2): 
    if arr1[i]<= arr2[j]:
        newarr.append(arr1[i])
        i+=1
    else: 
        newarr.append(arr2[j])
        j+=1
while i<len(arr1):
    newarr.append(arr1[i])
    i+=1
while j<len(arr2):
    newarr.append(arr2[j])
    j+=1
print(newarr)

#17
"""n= input()
arr = [int(x) for x in input().split()]
a = [int(x) for x in input().split()]
i,j = a[0],a[1]
val = arr.pop(i)
arr.insert(j, val)
print(arr)"""