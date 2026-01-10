class Employee:
    Company = "WebSoft" # class attribute
    Address = "Dohs, Pallabi, Mirpur-12, Dhaka"
    language = "Python"
    salary = 50000
    def getInfo(self):
        print("Name:", self.name)
        print("Company:", self.Company)
        print("Company address:", self.Address)
        print("Language:", self.language)
        print("Salary:", self.salary)
    
    @staticmethod # use this when we don't want to pass object
    def getIn():
        print("Hi, I'm Lulu")

harry = Employee()
harry.name = "Somdhir Pola" # object/instance attribute
harry.getInfo()
harry.getIn()