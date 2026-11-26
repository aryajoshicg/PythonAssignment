#que 31
# n = input("Enter a character: ")
# for i in range(len(n)):
#     for j in range(i):
#         if n[i]==n[j]:
#             print(n[i], "/", n[j], "is same ; all unequal pairs are different")
#     print()

#que 32
# n = input("Enter a character: ")
# vowels = "AEIOU"
# for i in n:
#     if i in vowels:
#         for j in n:
#             if j not in vowels:
#                 print(i, j)

#que 33
# n = input("Enter a character: ")
# for i in range(len(n)):
#     for j in range(i+1,len(n)):
#         if 65<=ord(n[i])<=90 and 65<=ord(n[j])<=90:
#             print(n[i], n[j])
#         elif 97<=ord(n[i])<=122 and 97<=ord(n[j])<=122:
#             print(n[i], n[j])
#         else:
#             pass
# print()

#que 34
# n = input("Enter a character: ")
# for i in range(len(n)):
#     for j in range(i+1, len(n)):
#         if 65<=ord(n[i])<=90 and 65<=ord(n[j])<=90:
#             print(abs(ord(n[i])- ord(n[j])))

#que 35
# n = input("Enter a character: ")
# for i in range(len(n)):
#     for j in range(i+1, len(n)):
#         if 65<=ord(n[i])<=90 and 65<=ord(n[j])<=90:
#             if ord(n[i])>ord(n[j]):
#                 print((n[i]), "-",(n[j]), "is decreasing")
#             elif ord(n[i])<ord(n[j]):
#                 print((n[i]), "-", (n[j]), "is increasing")
#             else:
#                 print((n[i]),(n[j]), "are same")
#         print()