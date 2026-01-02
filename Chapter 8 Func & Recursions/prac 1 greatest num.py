def greatest3(a, b, c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c

x = int(input("Enter num: "))
y = int(input("Enter num: "))
z = int(input("Enter num: "))

print("Greatest num is:", greatest3(x, y, z))