def nearest_number(numbers, target=0):
    closest = numbers[0]
    for num in numbers:
        if abs(num - target) < abs(closest - target):
            closest = num
    return closest
print(nearest_number([1, 2, 3], 5))
print(nearest_number((10, 20, 30), 16))
print(nearest_number([1.5, 2.7, 3.1], 2.2))
print(nearest_number([1, 2, 3]))

