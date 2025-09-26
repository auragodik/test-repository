def nearest_number(numbers, target=0):
    if type(numbers) != list and type(numbers) != tuple:
        print("Ошибка: нужен список или кортеж чисел")
        return None
    numbers = sorted(numbers, key=lambda x: abs(x - target))
    closest = numbers[0]
    return closest

print(nearest_number([312, 996, 31, 1991], 1000))
print(nearest_number([5, 20.18, 103, 4], 27))
print(nearest_number("12345", 3))