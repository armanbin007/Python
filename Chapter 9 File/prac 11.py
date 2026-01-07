import os

old_name = "x.txt"
new_name = "renamed by python.txt"

os.rename(old_name, new_name)

print("File renamed successfully")
