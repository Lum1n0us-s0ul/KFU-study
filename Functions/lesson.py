def square(x): 
    result = x*x
    return result
print(square(4))
print(square(6))


def area(width, height): 
    return width*height

def format_name(first,last): 
    return print(first.title().strip(), last.title().strip())

def final_price(price, percent=10): 
    return (price * 10)/100

def is_valid_score(score):
    if 0<=score<=100:
        return True
    else: return False

def average(scores):
    if not scores:
        return None
    else: return sum(scores)/len(scores)
def count_words(text):
    d = {}
    for i in text.split(): 
        if i not in d: 
            d[i.lower()] = 0
        d[i.lower()]+=1 
    return d 
print(count_words("red Red Blue"))