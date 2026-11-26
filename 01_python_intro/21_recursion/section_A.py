# def show(n):
#     if n == 0:
#         print("stop")
#         return
#     print(n)
#     show(n-1)
#     print(n)
# show(2)
# This gives 2, 1, stop, 1, 2



# def total(n):
#     if n == 0:
#         return 0
#     return n + total(n - 1)
# base case = if n == 0



# def count(n):
#     if n == 0:
#         return
#     count(n + 1)
#     The function does not reach its base case because it uses n + 1 instead of n - 1.
# def count(n):
#     if n == 0:
#         return
#     print(n)
#     count(n - 1)
# count(2)



# def answer(n):
#     if n == 0:
#         return 0
#     n + answer(n - 1)
# print(answer(3))
# returns None when called as answer(3)
# Corrected code:
# def answer(n):
#     if n == 0:
#         return 0
#     return n + answer(n - 1)
# print(answer(3))



