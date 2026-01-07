import random
'''
1 for Snake
-1 for Water
0 for Gun
'''
score = 0

def game(score):
    i = 0
    while(i < 3):
        computer = random.choice([1, 0, -1])
        youStr = input("Enter your choice: ")
        youDict = {"s" : 1, "w" : -1, "g" : 0}
        revDict = {1: "Snake", -1: "Water", 0: "Gun"}
        you = youDict[youStr]

        print(f"You chose {revDict[you]}\nComputer chose {revDict[computer]}\n")

        if(computer == you):
            print("Draw\nTry Again")

        else:
            if(computer - you == -1 or computer - you == 2):
                print("You lose!")
                score -= 1
            else:
                print("You won!!!")
                score += 1
        i += 1
    
    return score

with open ("Hi-score.txt", "w") as f:
        f.write(str(0))

score = game(score)

old = open("Hi-score.txt", "r")
x = old.read()
x = int(x)
if x < score:
    with open ("Hi-score.txt", "w") as f:
        f.write(str(score))

print(f"Your score is: {score}")
if score > x:
    print(f"Your highest score is: {score}")
else:
    print(f"Your highest score is: {x}")