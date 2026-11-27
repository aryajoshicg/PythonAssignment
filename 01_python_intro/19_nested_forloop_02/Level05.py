#que 36
# n = input("Enter a sentence: ")
# m = n.split()
# for m1 in m:
#     for m2 in m:
#         if m1 != m2:
#             print(m1, m2)

# que 37
# n = input("Enter a sentence: ")
# m = n.split()
# for m1 in m:
#     for m2 in m:
#         if m1 != m2 and len(m1) == len(m2):
#             print(m1, m2)

#que 38
# n = input("Enter a sentence: ")
# m = n.split()
# for m1 in m:
#     for m2 in m:
#         if m1 != m2 and m1[0] == m2[0]:
#             print(m1, m2) 

# que 39
# n = input("Enter a sentence: ")
# m = n.split()
# for m1 in m:
#     for m2 in m:
#         if m1 != m2 and m1[len(m1)-1] == m2[len(m2)-1]:
#             print(m1, m2)

# que 40
# n = input("Enter a sentence: ")
# m = n.split()
# for m1 in range(len(m)):
#     for m2 in range(m1 +1, len(m)):
#         for chr in m[m1]:
#             if chr in m[m2]:
#                 print(m[m1], "-", m[m2])
#                 break


# que 41
# n = input("Enter a sentence: ")
# m = n.split()
# for m1 in m:
#     for m2 in m:
#         if m1 != m2:
#             print(m1, m2, abs(len(m1)-len(m2)))

#que 42
# n = input("Enter a sentence: ")
# m = n.split()
# longest = m[0]
# shortest = m[0]
# for m1 in m:
#     for m2 in m:
#         if len(m1)>len(longest):
#             longest = m1
#         if len(m2)<len(shortest):
#             shortest = m2
# print("Longest", longest)
# print("Shortest", shortest)
        
