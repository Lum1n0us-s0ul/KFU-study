gradebook = {}
####
while True:
    print("1 / Add student")
    print("2 / Add grade")
    print("3 / Report")
    print("0 / Exit")
    
    command = input()
    
    if command == "0":
        break
    elif command == "1":
        student_id = input()
        name = input()
        if not student_id or not name:
            print("Invalid input")
        elif student_id in gradebook:
            print("Duplicate ID")
        else:
            gradebook[student_id] = {"name": name, "scores": []}
    elif command == "2":
        student_id = input()
        if student_id not in gradebook:
            print("Unknown ID")
        else:
            score = int(input())
            if 0 <= score <= 100:
                gradebook[student_id]["scores"].append(score)
            else:
                print("Invalid range")
    elif command == "3":
        if not gradebook:
            print("No students")
        else:
            for sid, info in gradebook.items():
                if not info["scores"]:
                    print(f"{sid} {info['name']} No grades")
                else:
                    avg = sum(info["scores"]) / len(info["scores"])
                    print(f"{sid} {info['name']} {avg:.1f}")
    else:
        print("Unknown command")