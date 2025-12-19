print("Enter 4 numbers: ")
num1 = int(input("Number 1: "))
num2 = int(input("Number 2: "))
num3 = int(input("Number 3: "))
num4 = int(input("Number 4: "))

if (num1 >= num2) and (num1 >= num3) and (num1 >= num4):
    print(f"The greatest number is: {num1}")

elif (num2 >= num1) and (num2 >= num3) and (num2 >= num4):
    print(f"The greatest number is: {num2}")

elif (num3 >= num1) and (num3 >= num2) and (num3 >= num4):
    print(f"The greatest number is: {num3}")

else:
    print(f"The greatest number is: {num4}")