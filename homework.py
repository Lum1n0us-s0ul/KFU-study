from abc import abstractmethod
class Product:
    def __init__(self,name,price):
        self.name = name 
        if price <= 0:
            self._price = 0
        else: self._price = price

    @property
    def price(self):
        return self._price

    def discount(self, percent): 
        if 0<=percent <= 100:
            self._price *= 1 - percent/100  
            return True
        return False
item = Product("Laptop", 1000)
print(item.price)

print(item.discount(20))
print(item.price)

print(item.discount(150))
print(item.price)

bad_item = Product("Pen", -5)
print(bad_item.price)


#h2

class Timer: 
    def __init__(self, seconds = 0):
        self.seconds = seconds
    def tick(self, step = 1): 
        self.seconds = max(0, (self.seconds-step))
        return self.seconds
    def is_done(self): 
        return self.seconds ==0

timer1 = Timer(4)
timer1.tick()
timer1.tick(2)
print(timer1.seconds)

#h3

class Course:
    def __init__(self, title):
        self.title = title
        self.list = []

    def enroll(self, name ): 
        if name.strip():
            self.list.append(name.strip())
            return True 
        return False
    def count(self):
        return self.list

course = Course("Python")
print(course.title)
print(course.enroll("michael"))
print(course.enroll("Mia"))

#h4

class Email:
    def send(self, message):
        return f"Email: {message}"

class SMS:
    def send(self, message):
        return f"SMS: {message}"

def notify_all(channels, message):
    results = []
    for channel in channels:          # one loop
        results.append(channel.send(message))
    return results

#h5 
class Library:
    def __init__(self, long_threshold=300):
        self.books = []
        self.long_threshold = long_threshold

    def add(self, book):
        self.books.append(book)

    def find(self, title):
        for book in self.books:
            if book.title == title:
                return book
        return None

    def long_titles(self):
        return [
            book.title
            for book in self.books
            if book.pages > self.long_threshold
        ]

#h6 
class Exporter(ABC):
    @abstractmethod
    def export(self, rows):
        pass

class TextExporter(Exporter):
    def export(self, rows):
        return "\n".join(rows)

class CsvExporter(Exporter):
    def export(self, rows):
        return ",".join(rows)