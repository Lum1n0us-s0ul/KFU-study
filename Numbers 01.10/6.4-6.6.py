print('______________')
side1 = float(input("Enter side 1: "))
side2 = float(input("Enter side 2: "))
side3 = float(input("Enter side 3: "))

sides = [side1, side2, side3]
sides.sort()
a, b, c = sides[0], sides[1], sides[2]

if a + b <= c:
    print("Impossible triangle")
else:
    if a == b == c:
        side_type = "Equilateral"
    elif a == b or b == c or a == c:
        side_type = "Isosceles"
    else:
        side_type = "Scalene"

    if abs(a**2 + b**2 - c**2) < 0.001:
        angle_type = "Right-angled"
    elif a**2 + b**2 > c**2:
        angle_type = "Acute"
    else:
        angle_type = "Obtuse"

    print(f"Triangle is {side_type} and {angle_type}")




print('______________')
day = int(input("Enter day: "))
month = int(input("Enter month: "))
year = int(input("Enter year: "))

is_valid = True

if month < 1 or month > 12:
    is_valid = False
else:
    if month in [4, 6, 9, 11]:
        days_in_month = 30
    elif month == 2:
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            days_in_month = 29
        else:
            days_in_month = 28
    else:
        days_in_month = 31

    if day < 1 or day > days_in_month:
        is_valid = False

if is_valid:
    print("Valid date")
else:
    print("Invalid date")


print('______________')
p = input("Enter a password: ")

if p == "":
    print("invalid")
elif len(p) < 8:
    print("weak")
else:
    has_upper = p != p.lower()
    has_non_letter = not p.isalpha()

    if has_upper and has_non_letter:
        print("strong")
    elif has_upper or has_non_letter:
        print("medium")
    else:
        print("weak")