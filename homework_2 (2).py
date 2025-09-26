day = int(input('Введите вашу дату рождения: '))
month = int(input('Введите ваш месяц рождения: '))

if (month == 3 and day >= 21) or (month == 4 and day <= 20):
    print("your zodiac is oven")
elif (month == 4 and day >= 21) or (month == 5 and day <= 20):
    print("your zodiac is telec")
elif (month == 5 and day >= 21) or (month == 6 and day <= 21):
    print("your zodiac is bliznecy")
elif (month == 6 and day >= 22) or (month == 7 and day <= 22):
    print("your zodiac is rak")
elif (month == 7 and day >= 23) or (month == 8 and day <= 21):
    print("your zodiac is lev")
elif (month == 8 and day >= 22) or (month == 9 and day <= 23):
    print("your zodiac is deva")
elif (month == 9 and day >= 24) or (month == 10 and day <= 23):
    print("your zodiac is vesy")
elif (month == 10 and day >= 24) or (month == 11 and day <= 22):
    print("your zodiac is skorpion")
elif (month == 11 and day >= 23) or (month == 12 and day <= 21):
    print("your zodiac is strelec")
elif (month == 12 and day >= 22) or (month == 1 and day <= 20):
    print("your zodiac is kozerog")
elif (month == 1 and day >= 21) or (month == 2 and day <= 19):
    print("your zodiac is vodolei")
elif (month == 2 and day >= 20) or (month == 3 and day <= 20):
    print("your zodiac is ryby")
elif day < 1 or day > 31 and month < 1 or month > 12:
    print ('incorrect day') and print ("incorrect month")
else:
    print("incorrect date")
