word = "Donkey"

with open("prac 4.txt", "r") as f:
    content = f.read()

contentNew = content.replace("Donkey", "#####")
with open("prac 4.txt", "w") as f:
    content = f.write(contentNew)