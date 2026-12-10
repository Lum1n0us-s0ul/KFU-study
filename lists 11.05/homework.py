############################# TASK 12
"""word = input() 
k = int(input())
print(word[k:]+word[:k])"""
############################# TASK 13
"""word = input()
print(word[:word.index('@')])
print(word[word.index('@')+1:])"""
############################# TASK 14
"""word = input()
word = word[word.index('/')+1:]
for i in range(len(word)-1,1,-1):
    if word[i]=='.':
        print(word[:i])
        print(word[i+1:])
        break"""
############################# TASK 15
"""word = input()
subword = input()
print(word.replace(subword, ''))
"""
############################# TASK 16
"""word = input()
subword = input()
count = 0
for i in range(0, len(word)):
    sub = word[i:i+len(subword)]
    print(sub)
    if sub == subword:
        count+=1
print(count)"""
############################# TASK 17
word = input() 
word = word.replace(" ", '')
a = word.split(';')
print(a)
for i in range(len(a)-2,-1,-1):
    if a[i] != '':
        if i != 0:
            print(a[i] + ' / ', end='')
        else:
            print(a[i])