
numbers = []
for _ in range(5):
    numbers.append(float(input()))
print(min(numbers), max(numbers), sum(numbers))

existing_list = [5, -3, 2, -1, 0]
for i in range(len(existing_list)):
    if existing_list[i] < 0:
        existing_list[i] = 0

source_list = [1, 2, 3, 4, 5]
reversed_list = source_list[::-1]

names = ["Alice", "Bob", "Charlie", "David", "Eve"]
filtered_names = [name for name in names if len(name) >= 5]

list1 = [1, 3, 5]
list2 = [2, 4, 6]
merged = []
i = 0
j = 0
while i < len(list1) and j < len(list2):
    if list1[i] < list2[j]:
        merged.append(list1[i])
        i += 1
    else:
        merged.append(list2[j])
        j += 1
while i < len(list1):
    merged.append(list1[i])
    i += 1
while j < len(list2):
    merged.append(list2[j])
    j += 1

