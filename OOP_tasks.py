from abc import ABC, abstractmethod
import math
print("Task 1")
class Book: 
    def __init__(self, title, author,pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self): 
        return f"{self.title} - {self.author} ({self.pages})"

    def is_long(self):
        return self.pages>300

book1 = Book("Python", "Ann", 350)
book2 = Book("Golang", "Michael", 150)
print(book1.is_long()) 
print(book2.is_long()) 
print(book1.info())
print("Task 2")
class Counter:
    def __init__(self, start=0):
        self.start = start


    def increase(self, add):
        self.start += add
        return self.start
    
    def reset(self): 
        self.start =0
        return self.start

print(Counter(4).increase(5))
print(Counter(10).reset())
first = Counter(4)
print(first.start)
first.reset()
print(first.start)

print("task 3")
class Book: 
    def __init__(self, title, author,pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self): 
        return f"{self.title} - {self.author} ({self.pages})"

    def is_long(self):
        return self.pages>300

a = [Book("A", "X", 300), Book("B", "Y", 40)] 
final = []
for i in a: 
    if i.pages>300: 
        final.append(i.title)
print(final)

print("task 4 ")

class Pet:
    def __init__(self, name, energy =50):
        self.name = name 
        self.energy = energy

    @property
    def energy(self):
        return self._energy

    @energy.setter
    def energy(self,value):
        self._energy = max(0, min(100, value))

    def rest(self):
        self.energy += 20
        return self.energy

    def play(self): 
        self.energy -=15
        return self.energy

cat = Pet("Milo", 95)
print( cat.rest()) 
print( cat.play()) 


print("task 5")

class Wallet:
    def __init__(self, balance = 0):
        self._balance = max(0,balance)

    @property
    def balance(self): 
        return self._balance

    def withdraw(self, value): 
        if value<=0 or value >self._balance:
            return False
        self._balance -=value
        return True
    def deposit(self,value): 
        if value <=0: 
            return False
        self._balance += value 
        return True

wallet = Wallet(100)
print(wallet.withdraw(120))
print(wallet.balance)
print(wallet.deposit(30))
print(wallet.balance)
print(wallet.withdraw(120))
print(wallet.balance)

print("task 6")

class Animal:
    def __init__(self, name,age):
        self.name = name 
        self.age = age

    def info(self): 
        return f"{self.name}, age {self.age}"

    def make_sound():
        return "..."

class Dog(Animal): 
    def make_sound():
        return "Woof"
class Cat(Animal):
    def make_sound():
        return "Meow"

class Bird(Animal): 
    def __init__(self, name, age, can_fly):
        super().__init__(name, age)
        self.can_fly = can_fly

    def make_sound():
        return "Chirp"

    def fly(self):
        if self.can_fly:
            return "Flying"
        return "cannot fly"

print(Bird("Kiwi", 2, False).fly())
print(Bird("Rio", 1, True).fly())
print(Dog.make_sound())
print(Cat.make_sound())
print(Bird.make_sound())

print("task 7")
class Animal:
    def __init__(self, name,age):
        self.name = name 
        self.age = age

    def info(self): 
        return f"{self.name}, age {self.age}"

    def make_sound():
        return "..."

class Dog(Animal): 
    def make_sound(self):
        return "Woof"
class Cat(Animal):
    def make_sound(self):
        return "Meow"

class Bird(Animal): 
    def __init__(self, name, age, can_fly):
        super().__init__(name, age)
        self.can_fly = can_fly

    def make_sound():
        return "Chirp"

    def fly(self):
        if self.can_fly:
            return "Flying"
        return "cannot fly"

def sound_report(animals):
    a = []
    for animal in animals:
        a.append(f"{animal.name}: {animal.make_sound()}")
    return a
arr = [Dog("Rex", 3), Cat("Mia", 2)]
print(sound_report(arr))

print("task 8")

class Animal:
    def __init__(self, name,age):
        self.name = name 
        self.age = age

    def info(self): 
        return f"{self.name}, age {self.age}"

    def make_sound():
        return "..."

class Dog(Animal): 
    def make_sound(self):
        return "Woof"
class Cat(Animal):
    def make_sound(self):
        return "Meow"

class Bird(Animal): 
    def __init__(self, name, age, can_fly):
        super().__init__(name, age)
        self.can_fly = can_fly

    def make_sound():
        return "Chirp"

    def fly(self):
        if self.can_fly:
            return "Flying"
        return "cannot fly"
class Shelter:
    def __init__(self):
        self.list = []

    def add(self, animal):
        self.list.append(animal)

    def remove(self,animal): 
        for x in self.list:
            if x.name == animal:
                self.list.remove(x)
                return True
        return False
    
    def names(self): 
        return [x.name for x in self.list]

    def sounds(self): 
        return sound_report(self.list)




def sound_report(animals):
    a = []
    for animal in animals:
        a.append(f"{animal.name}: {animal.make_sound()}")
    return a

dog = Dog("Rex", 3)
cat = Cat("Mia", 2)

shelter = Shelter()
shelter.add(dog)
shelter.add(cat)
print(shelter.names())
print(shelter.sounds())
print(shelter.remove('Rex'))
print(shelter.names())
print(shelter.sounds())

print("task 9")

class Shape:

    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape): 
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width *self.height

class Circle(Shape): 
    def __init__(self, radius):
        self.radius  = radius 
    def area(self):
        return (self.radius ** 2 ) * math.pi 

def total_area(shapes):
    total = 0 
    for i in shapes: 
        total += i.area()
    return total
print(Rectangle(3, 4).area() )
print(Circle(1).area() )
print(total_area([Rectangle(3, 4),Circle(1)]))

print("task 10")

class Ticket:
    total = 0

    def __init__(self, name):
        self.name = name 
        Ticket.total +=1

    @classmethod
    def from_text(cls,text): 
        return cls(text.strip())

    @staticmethod
    def valid_name(text): 
        return bool(text.strip())

ticket1 = Ticket("mia")
ticket2 = Ticket.from_text(" Mark ")
print(ticket1.name)
print(Ticket.total)
print(Ticket.valid_name("   ")) 
print(Ticket.valid_name(" Mia "))