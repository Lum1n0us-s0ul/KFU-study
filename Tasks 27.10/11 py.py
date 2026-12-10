"""n = input()
if len(n)%2==0:
    print(n[int(len(n)/2)-1: int(len(n)/2+1)])
else: 
    print(n[len(n)//2])

n = input()
n1 = input()
find = False 
for k in range(len(n)+1):
    print(n[k:]+n[:k])
    if (n[k:]+n[:k]) == n1: 
        print("shifted by ", k)
        find = True
        break
if not find:
    print('Not a rotation')"""


h = '   hi   '
print(h.strip())
h = "JiiII"
print(h.lower())
print(h.upper())
print(h.replace("I", 'yo'))