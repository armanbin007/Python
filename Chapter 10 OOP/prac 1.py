class Programmer:
    company = "Microsoft"
    def __init__(x, lang, office, health_insurance):
        pass
        x.lang = lang
        x.office = office
        x.health_insurance = health_insurance

    def getInfo(x):
        print("Company:", x.company)
        print("Language:", x.lang)
        print("Ofiice:", x.office)
        print("Health Insurance:", x.health_insurance)
arman = Programmer("English", "Sydney", True)
arman.getInfo()
