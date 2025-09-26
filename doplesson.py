def discount():
    hw_points = int(input("Введите баллы за ДЗ: "))
    test_points = int(input("Введите баллы за тест: "))
    visits = int(input("Введите количество посещений: "))

    if 70 <= hw_points <= 80 and test_points > 80:
        return 3000
    elif 70 <= hw_points <= 80 and test_points > 60 and visits >= 8:
        return 2500
    elif 70 <= hw_points <= 80 and test_points > 60:
        return 2000
    elif 50 <= hw_points <= 60 and test_points > 80:
        return 2000
    elif 50 <= hw_points <= 60 and test_points > 60 and visits >= 6:
        return 2000
    elif 50 <= hw_points <= 60 and test_points > 60:
        return 1000
    else:
        return 0

dis = discount()
print(f"Ваша скидка: {dis} сом")