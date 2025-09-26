nums = [1, 2, 3, 4, 5]
a_lambda = list(map(lambda name: name * 10,nums ))
print(a_lambda)
b_lambda = list(filter(lambda name: name % 2 == 0, nums))
print(b_lambda)