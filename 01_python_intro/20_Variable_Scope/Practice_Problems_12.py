# que 01
# def func():
#     city = "Gwalior"
#     print(city)
# func()

#que 02
# school = "RVN"
# def func():
#     print(school)
# func()

# for i in range(1, 6):
#     x = i
# print(x)

# value = 100
# def test():
#     value = 200
#     print(value)
# test()
# print(value)

# clicks = 0
# def click():
#     global clicks
#     clicks += 1
# click()
# print(clicks)

# name = "Asha"
# def show():
#     print(name)
#     name = "Ravi"
# show()

# def outer():
#     message = "Hello Python"
#     def inner():
#         print(message)
#     inner()
# outer()

# def get_list():
#     return [10, 20, 30]
# numbers = get_list()
# numbers.append(40)
# print(numbers)

# def counter():
#     count = 0
#     def increment():
#         nonlocal count
#         count += 1
#         return count
#     return increment
# c = counter()
# print(c())
# print(c())
# print(c())

# x = 1
# def outer():
#     x = 2
#     def inner():
#         x = 3
#         print(x)
#     inner()
#     print(x)
# outer()
# print(x)

# for i in range(5):
#     print(i)
# print(i)
# In Python, a normal for loop does not create a separate scope. Therefore, its loop variable remains accessible after the loop


# def outer():
#     message = "Welcome to Python"
#     def inner():
#         print(message)
#     return inner
# new_function = outer()
# new_function()

# list = [10, 20, 30]
# print(list)
# print(list("hello"))
# The variable list replaces the built-in list() function. Therefore, Python cannot call it as a function anymore.