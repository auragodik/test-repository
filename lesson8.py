# Контекстный менеджер "with", работа с файлами
# file = open('new_file.txt', 'w')
# file.write('Бишкек, Кыргызстан.')
# file.close()
# w - write(запись, перезапись)
# a - add(запись, дозапись)
# x - exist (не дает перезаписать, только запись)
# with open('new_file.txt', 'a') as file:
#     file.write('\n добавляем строку')
# with open('new_file.txt', 'r') as new:
#     print(file.read())
from time import sleep

with open('new_file1.txt', 'r', encoding='utf-8') as file:
    for symbol in file.read():
        print(symbol.title(), end='')
        if symbol == ' ':
            continue
        sleep(0.5)
