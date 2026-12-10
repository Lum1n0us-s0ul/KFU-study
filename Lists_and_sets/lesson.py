empty = {}
student = {'name' : 'Mia'}
other = dict(name = ' Leo', year = 2 )
pairs = [('x', 10), ('y', 20)]
coords = dict(pairs)
print(coords)
print(type(empty))


grades = {'Mia': 84, 'Leo':91}
print(grades['Leo'])
print('Mia' in grades)
print(84 in grades)
print(len(grades))

grades = {'Mia': 84, 'Leo' : 0}
print(grades.get('Zoe'))
print(grades.get('Zoe', 0))
print(grades.get('Zoe', 100))

if 'Zoe' in grades: 
    print(grades['Zoe'])
else: 
    print('Not')

grades = {'Mia': 84, 'Leo': 91}
grades['Zoe'] = 77
grades['Mia'] = 90
removed = grades.pop('Leo')
print(removed) 
del grades['Zoe']
print(grades) 
print(grades.pop('unknown', None))

grades = {'Mia': 84, 'Leo':91}
print(list(grades.Keys()))
for name in grades.keys():
    print(name)

for name in grades: 
    print(name, grades[name])


grades = {'Mia': 84, 'Leo':91, 'Zoe':84}
print(list(grades.values()))

total = 0 

for score in grades.values():
    total += score
print(total)

grades = {'Mia': 84, 'Leo':91,}
print(list(grades.values()))
for name, score in grades.items():
    print(f'{name}: score')



d = {'a': 1, 'b' : 2}
view  = d.keys()
snapshot = list(view)
d['c'] = 3 
print(list(view))
print(snapshot)

word = 'banana'
counts = {}
for ch in word: 
    if ch not in counts:
        counts[ch] = 0
    counts[ch] +=1
print(counts)

stock = {'pen': 5, 'book': 0, 'bag': 0}
for name in list(stock.keys()):
    if stock[name] == 0: 
        del stock[name]
print(stock)