#que 31
n = input("Enter a string: ")
print(len(n))

#que 32
n = input("Enter a string: ")
for i in n:
    print(i, sep="\n")

#que 33
n = input("Enter a character: ").lower()
count = 0
for i in n:
    if i in "aeiou":
        count += 1
print(count)

#que 34
n = input("enter a character: ").lower()
count = 0
for i in n:
    if i not in "aeiou":
        count +=1 
print(count)

#que 35
n = input("Enter a string: ")
i = n.upper()
print(i)

# que 36
n = input("Enter a string: ")
i = n.lower()
print(i)

#que 37
n = input("Enter a character: ")
i = n[::-1]
print(i)

#que 38
n = input("Enter a character: ")
for i in n:
    if n == n[::-1]:
        i = True
    else:
        i = False
print(i)

#que 39
n = input("Enter a character: ").lower()
count = 0
for i in n:
    if i in "a":
        count +=1 
print(count)

#que 40
n = input("Enter a character: ")
print(n.replace(" ", ""))