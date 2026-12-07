#que 01
num = {4, 2, 4, 7}
print(num)

#que 02 
num = {1, 3, 5, 7}
print(5 in num)

#que 03
num = {2, 4, 6}
num.add(8)
print(num)

#que 04
num = {10, 20, 30, 40}
num.discard(20)
print(num)

#que 05
colors = {"red", "blue", "red", "green", "blue"}
print(len(colors))

#que 06
a = {1, 2, 3}
b = {3, 4, 5}
print(a | b)

#que 07
a = {2, 4, 6, 8}
b = {1, 2, 3, 4}
print(a & b)

#que 08
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a - b)

#que 09
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a ^ b)

#que 10
a = {5, 10, 15, 20}
a.discard(10)
a.discard(25)
print(a)

#que 11
id = {101, 102, 103, 104, 105}
id2 = {103, 104, 105, 106}
print(len(id & id2))

#que 12
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a - b)
print(b - a)

#que 13
a = {"Asha", "Ben", "Dev"}
b = {"Ben", "Cara", "Dev", "Eli"}
print(len(a | b))

#que 14
req_skills = {"Python", "SQL", "Git"}
skills = {"Python", "Git", "HTML"}
print(req_skills - skills)

#que 15
a = {1, 2, 3, 4}
b = {2, 3, 5}
c = {3, 4, 6}
d = a & b
e = b & c
f = c & a
g = d | e | f
h = d & e & f
i = g - h
print(i)