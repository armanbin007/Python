class Employee:
    Company = "WebSoft" # class attribute
    Address = "Dohs, Pallabi, Mirpur-12, Dhaka"
    language = "Python"
    salary = 50000
    
    def __init__(self, Company, language, salary): # dunder method which is automatically invoked
        print("Creating object...")
        self.Company = Company
        self.language = language
        self. salary = salary

    def getInfo(self):
        print("Name:", self.name)
        print("Company:", self.Company)
        print("Company address:", self.Address)
        print("Language:", self.language)
        print("Salary:", self.salary)

harry = Employee("IT Soft", "JavaScript", "58000")
harry.name = "Rohan" # object/instance attribute
harry.getInfo()