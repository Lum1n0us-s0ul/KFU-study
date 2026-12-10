spaces = input() 
old = input() 
new = input()

spaces = spaces.strip()

print(spaces.index(old))
spaces = spaces.replace(old, new, 10)
print(spaces)
