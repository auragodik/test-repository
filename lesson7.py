# #Lambda функции. Обработка исключений.
# # *args = arguments
# #**kwargs = keyword arguments
# # lambda_func = lambda n1, n2: n1 + n2
# # print(lambda_func(3, 4))
# # def def_func(n1, n2):
# #     return n1 + n2
# students = ('nurkanat', 'alena', 'albert', 'adilet', 'beksultan')
# sorted_students = sorted(students, key=lambda name: name.count('a'), reverse=True)
# print(sorted_students)
# map_students = list(map(lambda name: name * 3, students))
# filter_students = list(filter(lambda name:'e'in name, students))
#
# print(filter_students)
# def show_words (func, words):
#     for word in words:
#         print(func(word))
# show_words(
#     lambda word: word.title(),
#     ['apple', 'lemon', 'cherry']
# )
# cube_lambda = lambda a: a**3
# print(cube_lambda(5))
# caps_lambda = lambda word: word.upper()
# print(caps_lambda('inter'))
# nums = [1, 2, 3, 4, 5]
# a_lambda = list(map(lambda name: name * 10,nums ))
# print(a_lambda)
# b_lambda = list(filter(lambda name: name % 2 == 0, nums))
# print(b_lambda)
# adil = ['kyrgyz', 'russian', 'english', 'turkish']
# alim = ['kyrgyz', 'kazakh', 'russian']
# same_language = list(filter(lambda x: x in alim, adil))
# # same_language = [for x in x if alim in adil]
# print(same_language)
data = []
while True:
    print(data)
    try:
        temp = int(input('Введи температуру: '))
    except:
        print('вводи только числа')
        continue
    if -30 <= temp <= 10:
        print("холодно")
    elif temp >= 11 and temp <= 25:
        print('тепло')
    elif temp >= 26 and temp <= 40:
        print('жарко')
    else:
        print('температура несовместимая с жизнью')