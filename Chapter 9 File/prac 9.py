with open("this.txt") as f:
    con1 = f.read()
with open("this_copy.txt") as f:
    con2 = f.read()

if(con1 == con2):
    print("Files content are identical")
else:
    print("Files content aren't identical")