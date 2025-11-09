import csv

def register_student(student_id, name, filename='students.csv'):
    with open(filename, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([student_id, name])
    print(f'Student {name} registered.')
