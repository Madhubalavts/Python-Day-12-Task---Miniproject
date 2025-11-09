import csv

def assign_subject(student_id, subject, filename='subjects.csv'):
    with open(filename, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([student_id, subject])
    print(f'Subject {subject} assigned to student {student_id}.')
