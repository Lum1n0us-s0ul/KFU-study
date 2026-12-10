'''name = str(input('enter ur name\n'))
occup = str(input('enter ur profession\n'))
city = str(input('enter ur city\n'))
print(f'=== Business Card === \n Name: {name} \n Profession: {occup}\n City: {city} \n ===================')

def form (c): 
    return c*9/5 +32

celc = int(input('inseer ur temperature in celcius\n'))
far = form(celc)
print(f'Temp in Celcius:{celc} \n Temp in Farenheit: {far}')
'''
a = 1 
b = 2 
c = 3 
useless_var = 0
print(a,b,c)

useless_var = c
c = b 
b = a 
a = useless_var
print(a,b,c)