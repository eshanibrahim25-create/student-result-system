# Student Result Management System
students = []

def add_student():
    name = input("Enter student name: ")
    marks = list(map(int, input("Enter marks (comma separated): ").split(',')))
    total = sum(marks)
    avg = total / len(marks)
    grade = 'A' if avg >= 90 else 'B' if avg >= 75 else 'C'
    students.append({"name": name, "marks": marks, "total": total, "avg": avg, "grade": grade})
    print("Student added!")

# Add more functions for display, analysis etc.
print("Welcome to Student Result System")
add_student()  # Test