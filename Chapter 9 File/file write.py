st = "Hey, I'm Arman Bin Alauddin\nFull stack developer\nFull time job"
f = open("myfile.txt", "w")

f.write(st)
f.close()

f = open("newfile.txt")
lines = f.readlines()

print(lines, type(lines))
f.close()