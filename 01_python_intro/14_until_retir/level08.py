#que 71
n = [1, 5, 6, 7, 8]
odds = [i for i in n if i%2 != 0]
print(odds)

#que 72
n = [1, 2, 2, 3, 4, 4, 4]
result = []
for i in n:
    if i not in result:
        result.append(i)
print(result)

#que 73
a = [7, 4, 5]
b = [6, 2, 3]
print(a + b)

#que 74
arr = [4, 6, 7, 8]
arr2 = [2, 3, 4, 8]
for i in arr:
    if i in arr2:
        print(i, end=" ")

#que 75
n = [5, 6, 7]
a = n[-1:] + n[:-1]
print(a)

#que 76
n = [5, 6, 7]
a = n[1:] + n[:1]
print(a)

#que 77
n = [5, 6, 2, 3]
count = 0
for i in n:
    count += i
    avg = count/len(n)
    count2 = 0
    for i in n:
        if i> avg:
            count2 += 1
print(count2)

#que 78
n = [6, 8, -9, -5]
print(max(n))
print(min(n))

#que 79
n = [0, 0, 1, 0, 1, 1, 0, 1, 1]
count = 0
count2 = 0
for i in n:
    if i == 0:
        count +=1
    if i == 1:
        count2 +=1
print("zeros: ", count, ", ones: ", count2)

#que 80
arr = [3, 4, 5, 6, 7, 8]
odds = [i for i in arr if i %2 != 0]
even = [i for i in arr if i%2 == 0]
print("Odds: ", odds)
print("Evens: ", even)