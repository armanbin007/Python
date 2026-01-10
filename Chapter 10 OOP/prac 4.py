class Calculator:
    def __init__(self, n):
        self.n = n
    @staticmethod
    def hi():
        print("Hiiiiiiii")
    def square(n):
        print(f"Sqaure is: {n.n*n.n}")
    def cube(n):
        print(f"Cube is: {n.n*n.n*n.n}")
    def sqroot(n):
        print(f"Square root is: {round(n.n**(1/2), 2)}")

a = Calculator(2)
a.hi()
a.square()
a.cube()
a.sqroot()