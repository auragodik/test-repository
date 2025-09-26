data = ["Алина", "5", "Бек", "3", "Садыр", "4", "Жанылай", "2", "Айбек", "5"]
students = ['Алина', 'Бек', 'Садыр', 'Жанылай', 'Айбек']
grades = [5, 3, 4, 2, 5]
journal = dict(zip(students, grades))
excellent = [name for name, grade in journal.items() if grade == 5]
average = sum(grades) / len(grades)
print('Журнал: ', journal)
print('Отличники: ', excellent)
print('Средняя оценка: ', average)
# print(journal)
