# que 01
# def sum_even_positions(n):
#     if n < 10:
#         return 0
#     return (n // 10) % 10 + sum_even_positions(n // 100)
# print(sum_even_positions(583246))

# que 02
# def reverse_number(n, rev=0):
#     if n == 0:
#         return rev
#     return reverse_number(n // 10, rev * 10 + n % 10)
# print(reverse_number(4827))

# que 03
# def is_palindrome(s, start=0, end=None):
#     if end is None:
#         end = len(s) - 1
#     if start >= end:
#         return True
#     if s[start] != s[end]:
#         return False
#     return is_palindrome(s, start + 1, end - 1)
# print(is_palindrome("level"))

# que 04
# def count_character(s, ch):
#     if s == "":
#         return 0
#     if s[0] == ch:
#         return 1 + count_character(s[1:], ch)
#     return count_character(s[1:], ch)
# print(count_character("programming", "m"))

# que 05
# def gcd(a, b):
#     if b == 0:
#         return a
#     return gcd(b, a % b)
# print(gcd(48, 18))

# que 06
# def is_prime(n, divisor=2):
#     if divisor * divisor > n:
#         return True
#     if n % divisor == 0:
#         return False
#     return is_prime(n, divisor + 1)
# print(is_prime(29))

# que 07
# def remove_character(s, ch):
#     if s == "":
#         return ""
#     if s[0] == ch:
#         return remove_character(s[1:], ch)
#     return s[0] + remove_character(s[1:], ch)
# print(remove_character("mississippi", "s"))

# que 08
# def decimal_to_binary(n):
#     if n == 0:
#         return "0"
#     if n == 1:
#         return "1"
#     return decimal_to_binary(n // 2) + str(n % 2)
# print(decimal_to_binary(13))

# que 09
# def only_digits(s):
#     if s == "":
#         return True
#     if s[0] < '0' or s[0] > '9':
#         return False
#     return only_digits(s[1:])
# print(only_digits("50291"))

# que 10
# def digital_root(n):
#     if n < 10:
#         return n
#     return digital_root(sum_digits(n))
# def sum_digits(n):
#     if n == 0:
#         return 0
#     return n % 10 + sum_digits(n // 10)
# print(digital_root(9875))