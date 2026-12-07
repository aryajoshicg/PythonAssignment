#que 61
n = [1, 4, 9, 3, 5]
double = [i * 2 for i in n]
print(double)

#que 62
n = [1, 4, 5, 9, 3]
sq = [i * i for i in n]
print(sq)

#que 63
n = [7, 8, 4, 5]
print(list(reversed(n)))

#que 64
n = [3, 4, 5]
n.copy()
print(n)

#que 65
n = ["p", "o", "Q"]
m = input("Enter value: ")
if m in n:
    print("true")
else:
    print("false")

#que 66
n = [8, 4, 5, 2]
print(n.index(5))

#que 67
arr = [8, 3, 4, 5, 7, 7, 7]
print(arr.count(7))

#que 68
n = [8, 7, 4, 9]
if n == n.sort():
    print("true")
else:
    print("false")

#que 69
n = [9, 3, 5, 6]
m = max(n)
o = max(i for i in n if i != m)
print(o)

#que 70
n = [8, 3, 4, 6, 7]
m = min(n)
o = min(i for i in n if i != m)
print(o)
