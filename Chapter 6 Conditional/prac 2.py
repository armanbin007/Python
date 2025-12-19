m1 = 33
m2 = 60
m3 = 33
total = m1 + m2 + m3
percentage = (total / 300) * 100

if percentage >= 40:
    if m1 >= 33 and m2 >= 33 and m3 >= 33:
        print("Pass")
    else:
        print("Fail due to less marks in one or more subjects")
else:
    print("Fail due to less overall percentage")
    