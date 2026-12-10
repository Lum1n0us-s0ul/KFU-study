print("_____________task 9_____________")
original = input().split()
unique = []
seen = set()

for name in original:
    if name not in seen:
        unique.append(name)
        seen.add(name)

print("Unique:", unique)
print("Original:", original)
print("_____________task 10_____________")
n = int(input())
seats = []
seen = set()
repeated = set()

for i in range(n):
    row, seat = map(int, input().split())
    place = (row, seat)
    seats.append(place)

    if place in seen:
        repeated.add(place)
    else:
        seen.add(place)

print("Unique seats:", len(seen))
print("Repeated:", sorted(repeated))
print("Extra bookings:", len(seats) - len(seen))
print("_____________task 11_____________")
registered = set(input().lower().split())
n = int(input())

python = set()
data = set()
records = []

for i in range(n):
    topic, name = input().lower().split()
    records.append((topic, name))

    if topic == "python":
        python.add(name)
    elif topic == "data":
        data.add(name)

attended = python | data
both = python & data
exactly_one = python ^ data
absent = registered - attended
unexpected = attended - registered

print("Attended:", sorted(attended))
print("Both:", sorted(both))
print("Exactly one:", sorted(exactly_one))
print("Absent:", sorted(absent))
print("Unexpected:", sorted(unexpected))
print("Unique visitors:", len(attended))
print("_____________task 12_____________")
n = int(input())
numbers = tuple(map(int, input().split()))
target = int(input())

print("Ends:", numbers[0], numbers[-1])
print("Middle:", numbers[1:-1])
print("Count:", numbers.count(target))

if target in numbers:
    print("First index:", numbers.index(target))
else:
    print("First index:", -1)

print("Original:", numbers)
print("_____________task 13_____________")
n = int(input())
students = []

for i in range(n):
    name, score = input().split()
    students.append((name, int(score)))

max_score = students[0][1]

for name, score in students:
    if score > max_score:
        max_score = score

top_students = []

for name, score in students:
    if score == max_score:
        top_students.append(name)

print("Top score:", max_score)
print("Top students:", top_students)
print("_____________task 14___________")
names = set(input().split())
n = int(input())

for i in range(n):
    command, name = input().split()

    if command == "ADD":
        names.add(name)
    elif command == "DISCARD":
        names.discard(name)
    elif command == "REMOVE":
        names.remove(name)
    elif command == "HAS":
        print("HAS", name + ":", name in names)

print("Final:", sorted(names))
print("_____________task 15____________")
text1 = set(input().lower().split())
text2 = set(input().lower().split())

common = text1 & text2
all_words = text1 | text2

if len(all_words) == 0:
    overlap = 100.0
else:
    overlap = 100 * len(common) / len(all_words)

print("Common:", sorted(common))
print(f"Overlap: {overlap}%")
print("_____________task 16____________")
a = set(input().split())
b = set(input().split())
c = set(input().split())

all_three = a & b & c
only_a = a - b - c

print("All three:", sorted(all_three))
print("Only A:", sorted(only_a))
print("_____________task 17____________")
n = int(input())
routes = []
seen = set()

for i in range(n):
    a, b = input().split()

    if a < b:
        route = (a, b)
    else:
        route = (b, a)

    routes.append(route)
    seen.add(route)

print("Routes:", sorted(seen))
print("Duplicates:", len(routes) - len(seen))
print("_____________task 18____________")
n = int(input())
points = []

for i in range(n):
    name, x, y = input().split()
    x = int(x)
    y = int(y)

    distance = abs(x) + abs(y)
    points.append((name, x, y, distance))

farthest = points[0]

for point in points:
    if point[3] > farthest[3]:
        farthest = point

print("Farthest:", farthest[0])
print("Distance:", farthest[3])
print("_____________task 19_____________")
n = int(input())
groups = []

for i in range(n):
    group = set(input().split())
    groups.append(group)

if n == 0:
    any_group = set()
    every_group = set()
else:
    any_group = set()
    every_group = groups[0]

    for group in groups:
        any_group = any_group | group
        every_group = every_group & group

print("Any:", sorted(any_group))
print("Every:", sorted(every_group))
print("_____________task 20_____________")
a, b = map(int, input().split())
observed = set(map(int, input().split()))

all_numbers = set(range(a, b + 1))
missing = sorted(all_numbers - observed)

print("Missing:", missing)
print("Count:", len(missing))
print("_____________task 21_____________")
a = set(input().split())
b = set(input().split())
c = set(input().split())

all_names = a | b | c
all_three = a & b & c

exactly_one = set()

for name in all_names:
    count = 0

    if name in a:
        count += 1
    if name in b:
        count += 1
    if name in c:
        count += 1

    if count == 1:
        exactly_one.add(name)

print("Exactly one:", sorted(exactly_one))
print("All three:", sorted(all_three))
print("_____________task 22_____________")
n = int(input())
sessions = []

for i in range(n):
    name, start, end = input().split()
    sessions.append((name, int(start), int(end)))

overlaps = []

for i in range(n):
    for j in range(i + 1, n):
        if max(sessions[i][1], sessions[j][1]) < min(sessions[i][2], sessions[j][2]):
            overlaps.append((sessions[i][0], sessions[j][0]))

print("Overlaps:", overlaps)
print("_____________task 23_____________")
text = input().split(",")

tags = {tag.strip().lower() for tag in text if tag.strip()}

print("Tags:", sorted(tags))
print("Count:", len(tags))
print("_____________task 24_____________")
required = set(input().lower().split())
optional = set(input().lower().split())
known = set(input().lower().split())

missing = required - known
has_optional = len(optional & known) > 0

ready = len(missing) == 0 and has_optional

print("Ready:", ready)
print("Missing:", sorted(missing))
print("Has optional:", has_optional)
print("_____________task 25_____________")
registered = set(input().lower().split())
n = int(input())

python = set()
data = set()
web = set()
records = []

for i in range(n):
    course, name = input().lower().split()
    records.append((course, name))

    if course == "python":
        python.add(name)
    elif course == "data":
        data.add(name)
    elif course == "web":
        web.add(name)

attended = python | data | web
all_three = python & data & web

at_least_two = (python & data) | (python & web) | (data & web)

exactly_one = set()

for name in attended:
    count = 0

    if name in python:
        count += 1
    if name in data:
        count += 1
    if name in web:
        count += 1

    if count == 1:
        exactly_one.add(name)

absent = registered - attended
unregistered = attended - registered

print("Attended:", sorted(attended))
print("At least two:", sorted(at_least_two))
print("All three:", sorted(all_three))
print("Exactly one:", sorted(exactly_one))
print("Absent:", sorted(absent))
print("Unregistered:", sorted(unregistered))