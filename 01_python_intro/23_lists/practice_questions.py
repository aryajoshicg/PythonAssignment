#que 01
num = [1, 2, 3, 4, 5]
print(num[0])
print(num[4])

#que 02
names = ["rani", "diya", "jaya", "anya", "rina"]
names[1] = "sana"
print(names)

#que 03
num = [98, 78, 56, 324]
for number in num:
    print(number, end=" ")

#que 04
num = [5, 9, 3, 6]
num.append(4)
print(num)
num.insert(1, 7)
print(num)
num.extend([9, 4])
print(num)

#que 05
num = [6, 7, 8]
num.remove(7)
print(num)
num.pop()
print(num)

#que 06
num = [3, 5, 7]
print(3 in num)

#que 07
num = [9, 8, 7]
print(len(num))

#que 08
num = [1, 1, 2, 3, 4, 5, 5, 5, 6, 7]
print(num[:5])

#que 09
num = [1, 2, 3, 3, 4, 5, 5, 5, 6, 7, 8, 9]
print(num[::2])

# que 10
num = [1, 2, 2, 3, 3, 4, 5]
print(num[::-1])

#que 11
num = [
    [1, 2, 3],
    [2, 3, 4],
    [3, 4, 5]
]
print(num[1])

#que 12
num = [
    [1, 2],
    [2, 3]
]
for row in num:
    for value in row:
        print(value, end=" ")
    print()

#que 13
num = [
    [1, 2],
    [3, 4]
]
count = 0
for row in num[0]:
    count += row
for cols in num[1]:
    count += cols
print(count)

#que 14
n = [
    [1, 2],
    [3, 4]
]
m = [
    [5, 6], 
    [7, 8]
]
z = [
    [0, 0],
    [0, 0]
]
for row in range(2):
    for column in range(2):
        z[row][column] = n[row][column] + m[row][column]
print(z)