# def reverse_text(text):
#     if text == "":
#         return ""
#     return reverse_text(text[1:]) + text[0]
# print(reverse_text("cat"))
# print(reverse_text("a"))
# print(reverse_text(""))



# def fibonacci(n):
#     if n == 0:
#         return 0
#     elif n == 1:
#         return 1
#     else:
#         return fibonacci(n - 1) + fibonacci(n - 2)
# print(fibonacci(0))  
# print(fibonacci(1))  
# print(fibonacci(6))  


# def mystery(n):
#     if n <= 1:
#         return n
#     return mystery(n - 1) + mystery(n - 2)
# myatery(0) returns 0 because n<=1
# mystery(1) returns 1 because n<=1
# mystery(2) returns mystery(1) + mystery(0) = 1+0=1