"""a = [18,22,20,17,25]
print(a[0])
print(a[-1])
for i in a: 
    if i>20:
        print(i)
sum = 0 
for i in range(len(a)): 
    sum+=a[i]
print(a[i]/len(a))"""



"""a = [5,8, 11,14,17,20]
arr = []
for i in range(len(a)): 
    if a[i]%2==0: 
        arr.append(a[i])
print(a)
print(arr)"""

"""a = [1,2,3,4,5]
k = int(input())

arr = a[k:] + a[:k]
print(a)
print(arr)"""

"""a = ["coco", "soul", "up"]
arr = a.append("inside out")
aar = a.insert(1, "luca") 
removed = a.pop(0)
copy = sorted(a)
print(a)
print(removed)
print(copy)"""

a = [12,20,10,9,15]
asort = sorted(a)
print(asort)
popping = asort.remove(9) 
print(asort)