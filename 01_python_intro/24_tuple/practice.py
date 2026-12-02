# que 01
num = (1, 2, 3, 4, 5)
print(num)

#que 02
intro = ("Aarya", 19, "Bhopal")
print(intro)

#que 03
fruits = ("Papaya", "Mango", "Orange", "Cherry", "Kiwi", "Pear")
print(fruits[:3:2] + fruits[5:6])

#que 04
num = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(num[1:6])

#que 05
num = (1, 2, 3, 4, 5)
print(num[::-1])

#que 06
num = (1, 2, 3, 4)
num2 = (7, 8, 9)
print(num + num2)

#que 07
num = (1, 2, 3)
print(num*3)

#que 08
num = (24, 89, 50, 63)
print(50 in num)

#que 09
num = (10, 6, 7, 10, 4, 10)
print(num.count(10))

#que 10
num = (2, 5, 8, 5, 12)
print(max(num))
print(min(num))
print(sum(num))

#que 11
num = (1, 2, 4, 5)
for i in num:
    print(i, end=" ")

#que 12
num = (3)
print(type(num))
num = (3,)
print(type(num))

#que 13
num = (1, 2, 3, 4)
num[2] = 7
print(num)
# It gives TypeError because Tuple is immutable.

#que 14
portfolio = ("Aashi", 19, 98)
print(*portfolio)

#que 15
a = 4
b = 8
a, b = b, a
print(a)
print(b)