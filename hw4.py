data_tuple = ('h', 6.13, 'C', 'e', 'T', True, 'k', 'e', 3, 'e', 1, 'g')
letters = []
numbers = []
for item in data_tuple:
    if type(item) == str:
        letters.append(item)
    else:
        numbers.append(item)
numbers.remove(6.13)
numbers.remove(True)
letters.append(True)
numbers.insert(numbers.index(1), 2)
numbers.sort()
letters.reverse()
letters = ['E' if ch == 'e' else 't' if ch == 'T' else ch for ch in letters]
numbers = [x**2 for x in numbers]
letters = tuple(letters)
numbers = tuple(numbers)
print("letters =", letters)
print("numbers =", numbers)