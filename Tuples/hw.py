"""d ={'name': "Mia", "city" : 'Kazan', 'year' : 2026}
d['city'] = 'samara'
d['course'] = 'python'
print(d)
print(list(d.keys()))

d = {'tea': 80, 'latte' : 90, 'cappucino':70}
print(d['tea'] if d.get('tea') else 'not found')
print(d['milk'] if d.get('milk') else 'not found')
print(d['latte'] if d.get('latte') else 'not found')


d={'pen' : 5 , 'book' : 0 , 'bag' : 3, 'pencil' : 0, 'laptop' : 12342}
print('total = ', sum(x for x in d.values()))
print('empty = ', [x for x in d if d[x] == 0])

summa= 0
empty = []

for item, value in d.items(): 
    summa = summa + value
    if value == 0: 
        empty.append(item)
print(summa)
print(empty)"""


"""word = 'banana'
d = dict()
for char in word: 
    if char not in d: 
        d[char] = 0
    d[char] += 1
d = dict()
for char in word:
    d[char] = d.get(char, 0) + 1
print(d)


word = input()
a = word.split()
total = {}
for item in a: 
    if item not in total:
        total[item] = 0
    total[item] += 1


maxi = -1
for item, value in total.items():
    if value > maxi: 
        maxi = value
        maxim = item
print(maxim)
"""

"""
records = {
    "Mia": [84, 91],
    "Leo": [70, 80]
}

print(records["Mia"][1])

records["Leo"].append(95)

print(f"Leo: {records['Leo']}")

word = input()
a = word.split()
total = {}
for item in a: 
    if len(item) not in total: 
        total[len(item)] = []
    total[len(item)].append(item)
print(total)

records = {
    "Mia": [80, 100],
    'Leo': [],
    "Zoe": [70]
}

total = 0
for item, value in records.items():
    if len(value) == 0: 
        print('No grades')
    else: 
        print(sum(value)/len(value))
        total += sum(value)
print(total/len(records))"""

#_________________________________Homework____________________________
# H14.1 
record = {"name": "Mia", "year": 1}
record["year"] = 2
record["city"] = "Kazan"
print(f"year {record['year']}; city {record['city']}")


# H14.2
points = {"Ann": 12, "Bob": 8, "Cy": 15}
total = sum(points.values())
above_10 = [name for name, score in points.items() if score > 10]
print(f"{total}; {above_10}")


# H14.3
text = "Hi hi bye"
words = text.lower().split()
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

result = [f"{word}: {count}" for word, count in counts.items()]
print(result)


# H14.4 
directory = {"Ann": "A", "Bob": "B", "Cy": "A"}
reversed_dir = {}
for person, city in directory.items():
    if city not in reversed_dir:
        reversed_dir[city] = []
    reversed_dir[city].append(person)

output = [f"{city}: [{people}]" for city, people in reversed_dir.items()]
print(output)


# H14.5
stock1 = {"a": 2, "b": 1}
stock2 = {"b": 3, "c": 5}
merged = stock1.copy()
for key, val in stock2.items():
    merged[key] = merged.get(key, 0) + val
print(merged)


# H14.6
gradebook = {"Mia": [80, 90], "Leo": []}
for name, grades in gradebook.items():
    if grades:
        print(f"{name} {grades} -> {max(grades)}")
    else:
        print(f"{name} {grades} -> No grades")