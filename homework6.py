def check_password(password):
    if len(password) < 6:
        return False

    digits = "0123456789"
    uppers = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lowers = "abcdefghijklmnopqrstuvwxyz"
    symbols = "!@#$%^&*()-_=+[]{};:,.<>?/|\\"

    has_digit = False
    has_upper = False
    has_lower = False
    has_symbol = False

    for i in range(len(password)):
        if password[i] in digits:
            has_digit = True
        elif password[i] in uppers:
            has_upper = True
        elif password[i] in lowers:
            has_lower = True
        elif password[i] in symbols:
            has_symbol = True

    if has_digit and has_upper and has_lower and has_symbol:
        return True
    else:
        return False
enter_password = input("Введите пароль: ")

if check_password(enter_password):
    print("Пароль надежный")
else:
    print("Пароль ненадежный")


