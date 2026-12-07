#que 41
n = input("Enter a sentence: ")
s = n.split()
print(len(s))

#que 42
n = input("Enter a sentence: ")
print(n.replace("a", "e"))

#que 43
n = input("Enter a string: ")
m = input("Enter a character: ")
for i in n:
    if i in m:
        print(True)
    else:
        pass

#que 44
n = input("Enter a string: ")
m = input("Enter another string: ")
if n == m:
    print("true")
else:
   print("false")

#que 45
n = input("Enter a string: ")
count = 0
for i in n:
    if i in "0123456789":
        count += 1
print(count)

#que 46
n = input("Enter a string: ")
count = 0
for i in n:
    if i == i.upper():
        count += 1
print(count)

#que 47
n = input("Enter a string: ")
count = 0
for i in n:
    if i == i.lower():
        count += 1
print(count)

#que 48
n = input("Enter a string: ")
for i in n:
    if i in "aeiouAEIOU":
        continue
    print(i, end="")

#que 49
n = input("Enter a string: ")
for i in n:
    if i in "0123456789":
        continue
    print(i, end="")

#que 50
n = input("Enter a character: ")
print(n.swapcase())
