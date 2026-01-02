def convCtoF(x):
    C = (x * (9/5)) + 32
    return C

x = float(input("Enter temp in celsius: "))
print(f"{x} Celsius to Fahrenheit:", round(convCtoF(x), 3))