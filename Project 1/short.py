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
    # Simplified logic
    # Explanation:
    # The logic is: Computer wins if difference is -1 or 2
    # Iteration proof: Snake(1) beats Water(-1), Water(-1) beats Gun(0), Gun(0) beats Snake(1)
    # Differences when computer wins: 1-(-1)=2, -1-0=-1, 0-1=-1

    
    if(computer - you == -1 or computer - you == 2):
        print("You lose!")
    else:
        print("You won!!!")