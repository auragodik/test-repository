def get_element():
    data = [1, 2, 3, 4, 5]
    while True:
        user_input = input("Введите индекс или 'q', для выхода: ")
        if user_input == "q":
            print("Программа завершена.")
            break
        try:
            index = int(user_input)
            print("Элемент:", data[index])
        except ValueError:
            print("Ошибка: нужно ввести число или 'q'.")
        except IndexError:
            print("Ошибка: индекс должен быть от 0 до", len(data) - 1)
get_element()