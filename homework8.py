def guess_num():
    low = 1
    high = 100
    attempts = []
    count = 0
    while True:
        if low > high:
            print("ошибка, введите корректное число")
            break
        guess = (low + high) // 2
        count += 1
        attempts.append(guess)
        print(f'возможно это: {guess}')
        answer = input('ваше число? да/больше/меньше: ').strip().lower()
        if answer == 'да':
            print(f'вы угадали загаданное число {guess} за {count} попыток!')
            with open('result.txt', 'a') as f:
                f.write(f'ваше число: {guess}\n')
                f.write(f'количество попыток: {count}\n')
                f.write(f'список попыток: {attempts}\n')
                f.write('-' * 30 + '\n')
            break
        elif answer == "больше":
            low = guess + 1
        elif answer == 'меньше':
            high = guess - 1
        else:
            print('введите корректный ответ: "да", "меньше", "больше"')

guess_num()