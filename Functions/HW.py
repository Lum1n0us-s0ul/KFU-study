"""def is_valid_score(score):
    if 0<=score<=100:
        return True
    else: return False"""


"""def count_words(text):
    d = {}
    for i in text.split(): 
        i = i.lower()
        if i not in d: 
            d[i] = 0
        d[i] += 1 
    return d """

"""def average(scores):
    if not scores:
        return None
    else: return sum(scores)/len(scores)

def with_bonus(scores, bonus):
  return [min(score + bonus, 100) for score in scores]
def summary(scores): 
    if not scores: 
        return None 
    else: return len(2), average(scores), max(scores)

def add_student(students, sid, name):
    sid = sid.strip()
    name = name.strip()
    if not sid or not name or sid in students:
        return False
    students[sid] = {"name": name, "scores": []}
    return True


def add_grade(students, sid, score):
    sid = sid.strip()
    if sid not in students or not (0 <= score <= 100):
        return False
    students[sid]["scores"].append(score)
    return True


def report(students):
    if not students:
        print("No students in the gradebook.")
        return

    print("\n--- Gradebook Report ---")
    for sid, info in students.items():
        avg = average(info["scores"])
        if avg is None:
            print(f"{sid} - {info['name']}: No grades yet")
        else:
            print(f"{sid} - {info['name']}: {info['scores']} (Avg: {avg:.2f})")

    print("------------------------\n")


def main():
    students = {}

    while True:
        print("1. Add Student")
        print("2. Add Grade")
        print("3. View Report")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            sid = input("Enter student ID: ")
            name = input("Enter student name: ")
            if add_student(students, sid, name):
                print("Student added successfully.\n")
            else:
                print("Error: ID/name cannot be blank, or ID already exists.\n")

        elif choice == "2":
            sid = input("Enter student ID: ")
            score = int(input("Enter score (0-100): "))
            if add_grade(students, sid, score):
                print("Grade added successfully.\n")
            else:
                print("Error: Student ID not found or score out of range (0-100).\n")


        elif choice == "3":
            report(students)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1-4.\n")


main()"""
def to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

def count_positive(nums):
    count = 0
    for num in nums:
        if num > 0:
            count += 1
    return count
def greeting(name, prefix="Hello"):
    return f"{prefix}, {name}!"

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
def merge_counts(a, b):
    result = a.copy()
    for word, count in b.items():
        result[word] = result.get(word, 0) + count
    return result
def find_student(students, sid):
    for student in students:
        if student.get("id") == sid:
            return student
    return None

def print_student_name(students, sid):
    record = find_student(students, sid)
    if record is not None:
        print(record["name"])
    else:
        print("Unknown ID")
