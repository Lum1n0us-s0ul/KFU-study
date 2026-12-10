
#start from the 9th
"""
############################TASK 9
line = input() 
line = line.replace(" ", "")
a = line.split(",")
print(len(a))
for i in range(len(a)):
    print(a[i], end="")
    if i!=len(a)-1:
        print(" | ", end="")"""

############################TASK 10

"""
spaces = input() 
old = input() 
new = input()

spaces = spaces.strip()

print(spaces.index(old))
spaces = spaces.replace(old, new, 10)
print(spaces)
"""

############################TASK 11

"""string = input() 
string = string.replace(' ', '')
a = string.split(';')
for i in range(len(a)):
    equal = a[i].index("=") 
    a[i] = a[i].replace("_", " ")
    print(a[i][:equal] + ": " + a[i][equal+1::])"""

############################TASK 18
"""
word = input() 
k = int(input())
print(word[:k] + '*'*(len(word) - (2*k)) + word[-k:])"""


############################TASK 19

"""word = input() 
line = input()
print(line.count(word))"""

############################TASK 20
"""line = input()
index1 = line.index("[")
index2 = line.index("]")

print(line[index1+1:index2])"""

############################TASK 21

"""line = input()
while '[' in line: 
    index1 = line.index('[')
    index2 = line.index(']')
    line = line.replace(line[index1:index2+1], "")

print(line)"""

############################TASK 22

"""word1 = input()
word2 = input()
for i in range(min(len(word1), len(word2))): 
    if word1[i] == word2[i]: 
        print(word1[i], end="")
    else: break"""

############################TASK 23

"""line = input() 
a = line.split()
totalk=0
totalword = ""
for i in range(len(a)): 
    k = line.count(a[i])
    if k > totalk:
        totalk = k 
        totalword = a[i]
print(totalk)
print(totalword)"""

############################TASK 24 

"""line = input()
k=1
totalline = ''
initi = line[0]
for i in range(1, len(line)):
    if line[i] == initi: 
        k+=1
    else: 
        totalline = totalline + initi+str(k)
        k=1
        initi = line[i]
totalline = totalline + initi + str(k)
print(totalline)"""

############################TASK 25

word1 = input()
word2 = input()
k=-1
slice = ''

for i in range(len(word1)):
    for j in range(len(word1)):
        slice = word1[i:j+1]
        if slice in word2: 
            if len(slice)>k:
                k = len(slice)
                totalslice = slice

print(totalslice)