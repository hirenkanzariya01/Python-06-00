# ? higher order function ?
# def add(a, b):
#     print(a + b)
# add(10, 20)


# ? sorted
# l = [15, 5, 10, 20, 25]
# sort = sorted(l ,  reverse=True)
# print(sort)


# name = ["Akash", "Vipul", "Vijay", "Binod"]
# def last(x):
#     return x[-1]
# print(sorted(name, key=last))


# ? Map
# l = [15, 5, 10, 20, 25]
# def my_fun(a):
#     return a * a


# square = list(map(lambda x: x * x, l))
# print(square)

# add = list(map(lambda x: x + 5, l))
# print(add)

# sales = [100, 200, 300, 400]
# with_tex = list(map(lambda x: x + (x * 18 / 100), sales))
# print(with_tex)

# ? filter
# sales = [150, 250, 320, 120, 110, 250]
# filter_Data = filter(lambda x: x > 200, sales)
# print(list(filter_Data))

# ? reduce
# from functools import reduce

# data = [10, 20, 30, 50, 40]


# total = reduce(lambda x, y: x + y, data)
# print(total)


# max_val = reduce(lambda x, y: x < y, data)
# print(max_val)


# def fun(a, b):
#     if a > b:
#         return a
#     else:
#         return b


# max_val = reduce(lambda x, y: x if x < y else y, data)
# print(max_val)


# ?  UUID Module
# import uuid
# print(uuid.uuid1())

# import pandas as pd
# import matplotlib.pyplot as plt 
# df = pd.DataFrame(
#     {
#         "Name": ["Raju", "Vivek", "Dev", "Smit", "Krunal", "Rakesh"],
#         "Gread": ["A", "A", "B", "C", "C", "A"],
#         "Performance": ["Excellent", "Excellent", "Average", "Low", "Low", "Excellent"],
#         "Marks": [92, 98, 70, 50, 60, 90],
#     }
# )
 