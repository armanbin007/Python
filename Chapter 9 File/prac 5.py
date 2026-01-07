words = ["salt", "donkey", "pass"]

with open("prac 4.txt", "r") as f:
    content = f.read()
for word in words:
    content = content.replace(word, "*"*len(word))
with open("prac 4.txt", "w") as f:
    f.write(content)