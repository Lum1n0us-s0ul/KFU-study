#tasks13.1-13.3
point1 = (3,-2)
x,y = point1
point2 = (x+2, y-1)
print(x,y)
print(point2)
print(point1)


students = [("Amina",82),
("Boris",57), ("Dina",91)]
passed = []
for student in students: 
    name, score = student
    if score > 60: 
        passed.append(name)
print(passed)
    
theHighest = 0
for student in students: 
    name, score = student
    if score>theHighest:
        winner = student 
print(winner[0], winner[1])

#tasks 13.4-13.6 

print('Tasks 13.4 - 13.6')

visits = ["ann", "bob", "ann", "eve", "bob"]
people = set(visits)

print(len(visits))
print(len(set(visits)))
print(len(visits) - len(set(visits)))
print(sorted(set(visits)))


Python= {"ann","bob","dan"}
Design= {"bob","eve"}
print(Python | Design)
print(Python & Design)
print(Python)
print(Design)
print(Python ^ Design)


required = {"python", "git"}
entered_text = " python SQL python "

entered_skills = set(entered_text.lower().split())

print(f"ready? {required<=entered_skills}", end=' ')
missing = required - entered_skills
extra = entered_skills - required


print(f"missing: {missing}, extra: {extra}")

#tasks 13.7-13.9

names =["ann","bob","ann","cy","bob"]
seen = set()
newnames = []
for i in names:
    if i not in seen:
        newnames.append(i)
        seen.add(i)

print(newnames)

raw = [" Python","SQL","python",""," "," Git"]
arr = [x.strip().lower() for x in raw if x.strip()]
totalset = set(arr)
print(totalset)


a={"ann","bob"}
b={"bob","cy"}
c={"bob","dan"}
unique = []
common = []
for i in a:
    if i not in b and i not in c: 
        unique.append(i)
    if i in b and i in c: 
        common.append(i)

for i in b:
    if i not in a and i not in c: 
        unique.append(i)

for i in c: 
    if i not in a and i not in b:
        unique.append(i)
print(f'exactly one: {unique}. all three {common}')



#homework 


values = (8,3,8,1,5)
print(f"ends: {values[0]},{values[-1]}. slice: {values[1:4]}. Count {values.count(8)}. Index: {values.index(1)}")
print(values)

text = "red blue red green blue"
arr = text.split()
sett = set(arr)
print(arr)
print(len(sett))
print(sorted(sett))


guests = {"ann", "bob"}

guests.add("cy")
guests.update(["bob", "dan"])
guests.discard("eve")
guests.remove("ann")

print(sorted(guests))

a={"python","git","sql"}
b={"git","sql","linux"}
c={"git","web"}

common = []
onlyA = [] 

for i in a: 
    if i in b and i in c: 
        common.append(i)
    if i not in b and i not in c: 
        onlyA.append(i)
print(common, onlyA)

text1 = "python makes code clear"
text2 = "clear code helps teams"

words1 = set(text1.lower().split())
words2 = set(text2.lower().split())

shared = words1 & words2
combined = words1 | words2

if len(combined) == 0:
    score = 100.0
else:
    score = (len(shared) / len(combined)) * 100

print(f"{score:.1f}%")

bookings = [(1,2), (1,3), (1,2), (2,1), (1,3), (1,3)]
uniqueseats = set(bookings)
repeated = {x for x in bookings if bookings.count(x)>1}
extra = []
extracount = 0
for i in bookings:
    if i not in extra: 
        extra.append(i)
    else: extracount+=1


print(len(uniqueseats), " unique seats")
print(len(repeated), " repeated IDs")
print(extracount, " extra records")
