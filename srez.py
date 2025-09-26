# expenses = []
# days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
# for day in days:
#     expense = float(input(f"Введите расход на {day}: "))
#     expenses.append(expense)
# total = sum(expenses)
# print("Общая сумма расходов за неделю:", total)
# average = round(total / 7, 1)
# print("Средний расход в день:", average)
while True:
    color = input("Введите цвет светофора (зеленый, желтый, красный) или 'выход' для завершения: ").lower()
    if color == "выход":
        print("Программа завершена.")
        break
    elif color == "красный":
        print("стой!")
    elif color == "желтый":
        print("готовься")
    elif color == "зеленый":
        print("иди!")
    else:
        print("Неверный запрос. Попробуйте снова.")
