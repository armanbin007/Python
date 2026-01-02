def avg():
    a = float(input("Enter num: "))
    b = float(input("Enter num: "))

    print("Average:", (a+b)/2)

def greet(name = "Osman Hadi"):  #def to make func. func with arguments
    gr = "Martyr " + name
    return gr

# avg()
# x = greet()
print(greet("Arman"))