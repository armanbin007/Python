s = set()
for i in range(8):
    num = float(input("Enter a number: "))
    s.add(num)

print("The unique numbers are:", s)

s1 = {18}
s2 = {"18"}

print(s1.union(s2))