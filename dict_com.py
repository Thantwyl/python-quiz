# Dictionary Comprehension Example

students = {"aung": 79, "kyaw": 90, "swe": 78, "mya": 92}
students_passed = {name:mark+20 for (name, mark) in students.items() if mark >= 80}
print(students_passed)

import random
names = ['kyaw', 'aung', 'swe', 'mya']
student_marks = {name:random.randint(70,100) for name in names}
print(student_marks)