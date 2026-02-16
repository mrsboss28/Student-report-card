# Student Report Card Application

def get_valid_marks(subject):
    while True:
        try:
            marks = int(input(f"Enter {subject} Marks (Out Of 100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks must be between 0 and 100. Try again.")
        except ValueError:
            print("Invalid input! Please enter a number.")


print("Press any following key")
total_students = int(input("Enter Total Students: "))

students = []

for i in range(total_students):
    print("*********************************************")
    name = input("Enter Student Name: ")

    english = get_valid_marks("English")
    math = get_valid_marks("Math")
    computer = get_valid_marks("Computer")

    total = english + math + computer

    # Multi-dimensional structure (list of dictionaries)
    students.append({
        "name": name,
        "english": english,
        "math": math,
        "computer": computer,
        "total": total
    })

# Sort students in descending order based on total marks
students.sort(key=lambda x: x["total"], reverse=True)

# Assign position
for index, student in enumerate(students):
    student["position"] = index + 1

# Display Report Card
print("****************Report Card*******************")
print("****************************************")

for student in students:
    print(f"Student Name: {student['name']}, "
          f"Position: {student['position']}, "
          f"Total: {student['total']}/300")
    print("****************************************")
