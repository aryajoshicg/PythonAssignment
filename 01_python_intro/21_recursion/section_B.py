# def countdown(n):
#     if n == 0:
#         print("Done!")
#         return
#     print(n)
#     countdown(n-1)
# countdown(3)


# def count_up(n):
#     for i in range(1, n+1):
#         print(i)
# count_up(4)


# def sum_to(n):
#     total = 0
#     for i in range(1, n+1):
#         total +=1
#     return total
# print(sum_to(5))
# print(sum_to(0))



# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *=i
#     return result
# print(factorial(4))
# print(factorial(0))


# def digit_sum(n):
#     total = 0
#     while n>0:
#         digit = n%10
#         total += digit
#         n = n//10
#     return total
# print(digit_sum(583))
# print(digit_sum(7))
# print(digit_sum(0))


# def power(base, exponent):
#     result = 1
#     for i in range(exponent):
#         result *= base
#     return result
# print(power(2,5))
# print(power(9,0))
# print(power(3,1))



# def count_digits(n):
#     if n<10:
#         return 1
#     return 1 + count_digits(n//10)
# print(count_digits(5382))
# print(count_digits(6))
# print(count_digits(8))


