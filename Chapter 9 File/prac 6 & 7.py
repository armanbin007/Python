# with open("log.txt") as f:
#     content = f.read()

# if("python" in content):
#     print("Found python")
# else:
#     print("Python not found") ans of 6

with open("log.txt") as f:
    lines = f.readlines()

lineNo = 1
for line in lines:
    if("python" in line):
        print(f"Found python, it's on line no: {lineNo}")
        break
    lineNo += 1

else:
    print("Python not found")