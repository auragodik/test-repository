day1 = input("Enter a number for first day: ").title()
day2 = input("Enter a number for second day: ").title()
day3 = input("Enter a number for third day: ").title()
day4 = input("Enter a number for fourth day: ").title()
day5 = input("Enter a number for fifth day: ").title()
day6 = input("Enter a number for sixth day: ").title()
day7 = input("Enter a number for seventh day: ").title()
summa = int(day1) + int(day2) + int(day3) + int(day4) + int(day5) + int(day6) + int(day7)
sredniy = summa / 7
sredniy = round(sredniy, 1)
summa = sredniy * 7
print(summa)
print(sredniy)