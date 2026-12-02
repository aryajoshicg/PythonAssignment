#que 01
num = 4, 7, 9
print(num)

#que 02
colors = "red", "blue", "green", "yellow"
print(colors)

# #que 03
num = (12, 5, 8, 20, 3)
count = 0
for i in num:
    count += 1
print(count)

#que 04
fruits = ("apple", "mango", "pear")
print("mango" in fruits)
print("cherry" in fruits)

#que 05
num = (2, 4, 6, 8, 10, 12)
print(num[1:4])

#que 06
num = (1, 3, 5)
num2 = (2, 4)
print(num + num2)

#que 07
hi = ("hi", "hello")
num = 5
print(hi * num)

#que 08
num = (5, 5, 8, 7, 9, 5, 5)
print(num.count(5))

#que 09
num = (8, 6, 3, 1)
print(min(num))
print(max(num))
print(sum(num))

#que 10
person = ("Anya", 22, "Mathura")
print(*person, sep="\n")

#que 11
num = (9, 8, 7, 6, 4, 2)
print(num[::-1])

#que 12
num, *num2, num3 = 10, 20, 30, 40, 50
print(num, num2, num3, sep="\n")

que 13
num = (7, 8, 6, 6)
print(num.index(6))

#que 14
num = 3, 4, 5
value = 25,
print(num + value)

#que 15
a = 17
b = 19
a, b = b, a
print(a)
print(b)
