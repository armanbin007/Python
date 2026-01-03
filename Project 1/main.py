import random
'''
1 for Snake
-1 for Water
0 for Gun
'''

computer = random.choice([1, 0, -1])
youStr = input("Enter your choice: ")
youDict = {"s" : 1, "w" : -1, "g" : 0}
revDict = {1: "Snake", -1: "Water", 0: "Gun"}
you = youDict[youStr]

print(f"You chose {revDict[you]}\nComputer chose {revDict[computer]}\n")

if(computer == you):
    print("Draw\nTry Again")

else:
    if(computer == -1 and you == 1):
        print("You won!!!")

    elif(computer == -1 and you == 0):
        print("You lose!")

    elif(computer == 1 and you == -1):
        print("You lose!")

    elif(computer == 1 and you == 0):
        print("You won!!!")

    elif(computer == 0 and you == 1):
        print("You lose!")

    elif(computer == 0 and you == -1):
        print("You won!!!")

    else:
        print("Something went wrong")