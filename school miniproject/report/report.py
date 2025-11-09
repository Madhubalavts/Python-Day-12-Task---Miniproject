import csv

def generate_student_report(filename='students.csv'):
    with open(filename, 'r') as f:
        reader = csv.reader(f)
        print('Student List:')
        for row in reader:
            print('ID:', row[0], 'Name:', row[1])
