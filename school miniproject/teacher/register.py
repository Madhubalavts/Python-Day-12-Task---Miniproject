import csv

def register_teacher(teacher_id, name, filename='teachers.csv'):
    with open(filename, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([teacher_id, name])
    print(f'Teacher {name} registered.')
