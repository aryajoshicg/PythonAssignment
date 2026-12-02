#que 01
num = [12, 7, 19, 4, 25]
print(num[0])
print(num[4])

#que 02
colors = ["red", "blue", "green", "yellow"]
print(colors[2])

#que 03
food = ["bread", "rice", "pasta", "soup", "salad"]
print(food[-2])

#que 04
score = [60, 75, 80, 90]
score[1] = 85
print(score)

#que 05
num = [3, 6, 9, 12, 15, 18]
print(num[:3])

#que 06
let = ["a", "b", "c", "d", "e"]
print(let[2:])

#que 07
num = [2, 4, 6, 8, 10, 12, 14]
print(num[::2])

#que 08
pyt = ["p", "y", "t", "h", "o"]
pyt.reverse()
print(pyt)

# que 09
num = [5, 10, 15]
num.append(20)
print(num)

#que 10
li1 = [1, 2, 3]
li2 = [4, 5]
li1.extend(li2)
print(li1)

#que 11
num = [4, 2, 4, 7, 4, 9]
print(num.count(4))

#que 12
num = [8, 3, 10, 1, 6]
num.sort()
print(num)

#que 13
num = [
    [11, 12, 13],
    [21, 22, 23]
]
print(num[1][0])

#que 14
m = [
    [1, 2, 3],
    [4, 5, 6]
]
for i in range(len(m[0])):
    n = m[0][0] + m[0][1] + m[0][2]
    for j in range(len(m[1])):
        o = m[1][0] + m[1][1] + m[1][2]
print("sum of m[0] =", n, "sum of m[1] =", o) 

#que 15
m = [
    [1, 2],
    [3, 4]
]
n = [
    [5, 6],
    [7, 8]
]
z = [
    [0, 0],
    [0, 0]
]
for row in range(2):
    for column in range(2):
        z[row][column] = m[row][column] + n[row][column]
print(z)

    