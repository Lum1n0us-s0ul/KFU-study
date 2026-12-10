############################# 09 
"""n = int(input())
students = {}
for i in range(n): 
    x,y = input().split()
    y = int(y)
    if x not in students:
        students[x] = []
    students[x].append(y)
k=0
for key,value in students.items():
    for i in value: 
        if max(value)>=60:
            print(key)
            k+=1
print(k)"""
############################# 10
"""n = int(input())
students = {}
for i in range(n): 
    course, name, score = input().split()
    score = int(score)
    if course not in students: 
        students[course] = []
        students[course] = [score, 1]
    else:
        students[course][0] += score
        students[course][1] += 1
    print(students)
for key,value in students.items(): 
    print(key, value[1], value[0]/value[1])"""
############################# 11

"""n = int(input())
students = {} 
for i in range(n): 
    id, name, score = input().split()
    score = int(score)
    if id not in students:
        students[id] = {}
    students[id] = {name: score}
print(students)
id, score = input().split()
score = int(score)
if id in students: 
    for i in students[id]:
        students[id][i] = score
else: 
    print('unknown id')

for key, value in students.items():
    print(key,value)

"""
############################# 12
"""
name = input()
year = input()
city = input()
d = {} 
d['name']  = name
d['year']  = int(year)
d['city']  = city
print(d)"""
############################# 13
"""a = [] 
n = int(input())
bigger = []
total = 0 
for i in range(n): 
    good, benefit = input().split()
    benefit = int(benefit)
    if benefit> 100: 
        bigger.append(good)
    total += benefit
print(total)
for i in bigger: 
    print(i)"""
############################# 14

"""n = input().lower()
a = n.split()
d = {}
for i in a:
    if i not in d: 
        d[i] = 0
    d[i] += 1
print(d)
"""
############################# 15
"""n = int(input())
d = {}
for i in range(n):
    name,city = input().split()
    if city not in d:
        d[city] = []
    d[city].append(name)
print(d)"""
############################# 16
"""a = {"pen" : 2, "book" : 1} 
b = {"book": 3, "bag": 5}
c = a and b
print(c)"""
############################# 17
"""n = int(input())
d = {}
for i in range(n): 
    a = [x for x in input().split()]
    d[a[0]] = []
    for i in range(1,len(a)):
        d[a[0]].append(int(a[i]))
for i in d: 
    if len(d[i]) == 0: 
        print(i, " no grades")
    else: 
        print(i, max(d[i]))"""
############################# 18
"""s = input().lower()
a = s.split()
total = -1
for i in a:
    if s.count(i) > total:
        total = s.count(i)
        maxs = i
print(maxs, total)"""
############################# 19
n = int(input())
d ={}
for i in range(n): 
    a = input().split()
    if a not in d: 
        d[a] = 0
    d[a] += 1