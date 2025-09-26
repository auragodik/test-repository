vowels = set('ёуеаоэыяиюaoeuiyАЁУЕОЭЫЯИЮAEUYIO')
letters = set('ёйцукенгшщзхъфывапролджэячсмитьбюqwertyuiopasdfghjklzxcvbnm'
              'ЁЙЦУКЕНГШЩЗФЫВАПРОЛДЯЧСМИТЬБЮQWERTYUIOPASDFGHJKLZXCVBNM')
while True:
    word = input("Введите слово, для выхода напишите 'exit'/'выход': ")
    if word.lower() in ('exit', 'выход'):
        print('Выход из программы')
        break
    total_letters = 0
    vowel_count = 0
    consonant_count = 0
    for bukva in word:
        if bukva in letters:
            total_letters += 1
            if bukva in vowels:
                vowel_count += 1
            else:
                consonant_count += 1
    if total_letters == 0:
         print('нет букв для анализа')
         continue
    vowels_percent = (consonant_count / total_letters) * 100
    consonant_percent = (vowel_count / total_letters) * 100
    vowels_percent = round(vowels_percent, 2)
    consonant_percent = round(consonant_percent, 2)
    print(word)
    print(f'Всего букв: {total_letters}')
    print(f'Гласных букв: {vowels_percent}')
    print(f'Согласных букв: {consonant_percent}')







