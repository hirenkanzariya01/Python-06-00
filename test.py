# import uuid

# print(uuid.uuid1())
# print(uuid.uuid4())


# ? higher order function
# todo higher order is a function which take another function as a argument and return another function as a resule
# 1. sorted (), map(), filter , reduce()


# ? sorted --- this function is use to sort element in asending and descding order
# number = [1, 10, 24, 9, 63, 22, 2]
# res = sorted(number, reverse=True)

# print(res)


# ? sort name
# names = ["Amit", "hiren", "bansi", "piyu"]
# print(sorted(names, reverse=True))


# ?  map() --this function applay  given function to every etarabal element

# number = [1, 2, 3, 4, 5, 6, 7]
# def square(x):
#     return x * x
# res = map(square, number)
# print(list(res))


# i = [1, 2, 3, 4]
# res = map(lambda x: x + 2, i)
# print(list(res))

# name = ["A", "B", "C"]
# u = map(lambda x: x.lower(), name)

# print(list(u))


# ? filter function -- > the filrer function is use to filter elements based on condition


# def getodd(x):
#     if x % 2 != 0:
#         return x


# num = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
# odd = filter(lambda x: x > 35, num)
# print(list(odd))


# from functools import reduce
# sum = reduce(lambda x, y: x + y, num)
# print(sum)


# from functools import reduce

# max = reduce(lambda x, y: x if x > y else y, num)
# print(max)


# ? SORT
# name = ["akash", "hiren", "avinas"]


# def aaa(X):
#     return X[-1]


# print(sorted(name, key=aaa))


price = [100, 200, 300, 400]
# res = map(lambda x: x + (x * 18 / 100), price)
# print(list(res))


# fil = filter(lambda x: x > 200, price)

# print(list(fil))


# name = ["aaaa", "akash", "jay", "r"]
# n = filter(lambda x: len(x) > 2, name)
# print(list(n))


# from functools import reduce

# marks = ["10", "20", "30", "10"]


# def total(a, b):
#     return a + b


# sum = reduce(total, marks)

# print(sum)


# import uuid

# print(uuid.uuid4())
# print(uuid.uuid3(uuid.NAMESPACE_DNS, "google kar lena"))
# print(uuid.uuid1())
# print(uuid.uuid5(uuid.NAMESPACE_DNS, "chet gpt kar lena"))
