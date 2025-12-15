marks = []

for i in range(6):
    score = float(input(f"Enter mark for student no {i+1}: "))
    marks.append(score)

    
marks.sort()
print(marks)