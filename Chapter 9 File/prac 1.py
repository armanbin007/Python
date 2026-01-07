with open ("poem.txt") as f:
    content = f.read()

if("Twinkle" in content):
    print("Twinkle is present in the poem")
else:
    print("Twinkle is not found!")