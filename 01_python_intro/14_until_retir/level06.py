#que 51
arr = [9, 7, 8]
print(*arr)

#que 52
n = [1, 4, 6]
total = 0
for i in n:
    total += i
print(total)

#que 53
n = [6, 3, 7, 2, 9, 19, 36, 6, 7]
print(max(n))

#que 54
n = [6, 3, 7, 2, 9, 19, 36, 6, 7]
print(min(n))

#que 55
n = [2, 5, 8, 9, 15, 42]
count = 0
for i in n:
    if i%2 == 0:
        count += 1
print(count)

#que 56
n = [2, 5, 8, 9, 15, 42]
count = 0
for i in n:
    if i%2 != 0:
        count += 1
print(count)

#que 57
n = [2, 8, -9, 6, -7, -11, 2]
for i in n:
    if i > 0:
        print(i, end=" ")

#que 58
n = [2, 8, -9, 6, -7, -11, 2]
for i in n:
    if i < 0:
        print(i, end=" ")

#que 59
n = [2, 8, -9, 16, -7, 11, 2]
for i in n:
    if i > 10:
        print(i, end=" ")

#que 60
n = [2, 8, -9, 16, -7, 11, 2]
count = 0
for i in n:
    count += i
    s = len(n)
print(count/s)