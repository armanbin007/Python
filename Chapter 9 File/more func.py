f = open("file007.txt")
line = f.readline()
while(line != ""):
    print(line, end="")
    line = f.readline()

f.close()
print("\n")
# another way to close file is:
with open("file007.txt") as f:
    print(f.read())

