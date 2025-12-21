x = int(input("Enter number: "))

if x <= 1:
    result = False
else:
    result = True
    for i in range(2, x):
        if (x%i) == 0:
            result = False
            break

print(f"{x} is a prime number:", result)