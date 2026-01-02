def sumNatural(x):
    if x <= 1:
        return x
    else:
        return x + sumNatural(x-1)

x = int(input("Enter number: "))
print(f"Sum of {x} is:", sumNatural(x))