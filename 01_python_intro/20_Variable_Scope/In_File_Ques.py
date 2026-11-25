# def show():
#     x = 10
#     print(x)
# show()
# local scope

# if True:
#     score = 50
# print(score)
# the code will work because 'if true' means the condition is always true





# def test():
#     value = 7
#     print(value)
# test()
# output - 7

# def test():
#     print(points)
#     points = 10
# test()
# output - UnboundLocalError
# reason - scope is below the print

# item = "pen"
# def show():
#     item = "book"
#     print(item)
# show()
# print(item)
# output - book, pen




# language = "Python"
# def show():
#     print(language)
# show()
# output - python

# total = 0
# def increase():
#     total += 1
# increase()
# output - UnboundLocalError

# names = []
# def add_name():
#     names.append("Asha")
# add_name()
# print(names)




# x = "G"
# def outer():
#     x = "E"
#     def inner():
#         print(x)
#     inner()
# outer()
# output - E

# len in len("hello") is build in scope

# because sum is already a build in variable





# def outer():
#     x = 4
#     def inner():
#         print(x)
#     inner()
# outer()
# output - 4

# enforces the value of nonlocal variable in local scoped function

# because then the x is global and not nonlocal





# x = 10
# def demo():
#     x = 20
#     print(x)
# demo()
# print(x)
# 20, 10

# x = 10
# def demo():
#     print(x)
#     x = 20
# demo()
# UnboundLocalError

# for value in []:
#     print(value)
# print(value)
# NameError

# data = {"count": 0}
# def update():
#     data["count"] += 1
# update()
# print(data)

# def outer():
#     x = 1
#     def inner():
#         return x
#     return inner
# f = outer()
# print(f())
# 1

# x = 9
# values = [x for x in range(3)]
# print(x)
# print(values)
# 9, [0, 1, 2]