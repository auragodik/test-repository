# Функции: виды параметров, возвращение данных, виды аргументов.
from random import choice

students = [9, 15, 16, 11, 14, 17, 2, 10, 6, 1, 4, 7, 3]
results = {}

while students:
    student_id = choice(students)
    name = input(f'enter tudent name {student_id}: ').title()
    rate = int(input(f'enter rate for {name}: '))
    results[name] = rate
    students.remove(sudent.id)

average_rate = sum(results.values()) / len(results)
