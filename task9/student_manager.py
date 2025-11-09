students = {}

def add_student(student_id, name):
    students[student_id] = name
    print(f"Added: {name}")

def remove_student(student_id):
    if student_id in students:
        print(f"Removed: {students.pop(student_id)}")
    else:
        print("Student not found!")

def display_students():
    if not students:
        print("No students available.")
    else:
        for sid, name in students.items():
            print(f"{sid}: {name}")
