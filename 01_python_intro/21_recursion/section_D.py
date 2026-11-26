# the base case returns 0, but the factorial of 0 is 1
# def factorial(n):
#     if n == 0:
#         return 1
#     return n * factorial(n - 1)
# print(factorial(0))  # 1
# print(factorial(4))  # 24


# the function calls stop_at_zero(n) without changing n. This causes infinite recursion
# def stop_at_zero(n):
#     if n == 0:
#         return
#     print(n)
#     stop_at_zero(n - 1)
# stop_at_zero(5)


# if a recursive function makes too many nested calls, it may use too much memory and exceed python's recursion limit.
# the python error that can occur is recursionerror.
# a loop may be a better choice for a very large counting task because it does not create a new function call for every number. therefore, it uses less memory and is more efficient.