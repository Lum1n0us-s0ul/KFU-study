def age_category(age):
    if age < 0:
        return "Invalid age"
    elif age < 12:
        return "Child"
    elif age <= 17:
        return "Teen"
    elif age <= 64:
        return "Adult"
    else:
        return "Senior"

def water_state(temp):
    if temp <= 0:
        return "Ice" 
    elif temp >= 100:
        return "Steam"
    else:
        return "Liquid"

def exam_result(score):
    if score < 0 or score > 100:
        return "Invalid score"
    elif score < 50:
        return "Fail"
    elif score < 70:
        return "Pass"
    elif score < 85:
        return "Merit"
    else:
        return "Distinction"

def coin_change(amount):
    if amount < 0:
        return "Invalid amount"
    
    notes_100 = amount // 100
    remainder = amount % 100
    
    notes_50 = remainder // 50
    remainder = remainder % 50
    
    notes_10 = remainder // 10
    
    return f"100s: {notes_100}, 50s: {notes_50}, 10s: {notes_10}"

def get_season(month):
    if month in [12, 1, 2]:
        return "Winter"
    elif month in [3, 4, 5]:
        return "Spring"
    elif month in [6, 7, 8]:
        return "Summer"
    elif month in [9, 10, 11]:
        return "Autumn"
    else:
        return "Invalid month"


print('Block B')

def taxi_fare(distance, hour):
    if distance < 0:
        return "Invalid distance"
    
    fare = 100 + (distance * 20)
    
    if hour >= 22 or hour < 6: 
        fare *= 1.5
        
    if fare < 150:
        fare = 150
        
    return fare

def speeding_fine(speed, limit):
    over = speed - limit
    if over <= 0:
        return "No fine"
    elif over <= 20:
        return "Fine: 500"
    elif over <= 40:
        return "Fine: 1500"
    else:
        return "Fine: 5000 + licence suspended"

def quadrant_finder(x, y):
    if x == 0 and y == 0:
        return "Origin"
    elif x == 0:
        return "Y-axis"
    elif y == 0:
        return "X-axis"
    elif x > 0 and y > 0:
        return "Quadrant I"
    elif x < 0 and y > 0:
        return "Quadrant II"
    elif x < 0 and y < 0:
        return "Quadrant III"
    else:
        return "Quadrant IV"
print('Block C')

def ticket_office(age, day, hour, is_student):
    if age < 0 or age > 120: return "Invalid age"
    if day not in ["weekday", "weekend"]: return "Invalid day"
    if hour < 0 or hour > 23: return "Invalid hour"
    if not isinstance(is_student, bool): return "Invalid student status"

    base_price = 100

    if age < 12:
        return 0  
    elif age >= 65:
        base_price *= 0.5 
    elif is_student:
        base_price *= 0.7  

    if day == "weekend":
        base_price *= 1.5  

    if 17 <= hour <= 21:
        base_price *= 1.2  

    return round(base_price, 2)

def perfect_date(day, month, year):
    # Validation
    if month < 1 or month > 12 or day < 1:
        return "Invalid date"
    
    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    
    # Leap year check
    is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
    if is_leap:
        days_in_month[1] = 29
        
    if day > days_in_month[month - 1]:
        return "Invalid day for this month"
    
    # Calculate day of the year
    day_of_year = sum(days_in_month[:month - 1]) + day
    
    return f"Day of the year: {day_of_year} (1-{365 + is_leap})"