from student.register import register_student
from subject.assign import assign_subject
from report.report import generate_student_report

register_student('S001', 'Alice')
assign_subject('S001', 'Math')
generate_student_report()
