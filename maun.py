import random

computer = random.choice([1, -1, 0])   # computer chooses randomly

youstr = input("enter your choice (s/w/g): ")

youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "snake", -1: "water", 0: "gun"}

# ✅ Check if input is valid
if youstr not in youDict:
    print("Invalid choice! Please enter only s, w, or g.")
else:
    you = youDict[youstr]
    print(f"you chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

    if computer == you:
        print("its draw")
    else:
        if (computer == -1 and you == 1):
            print("you win!")

        elif (computer == -1 and you == 0):
            print("you lose")

        elif (computer == 1 and you == -1):
            print("you lose!")

        elif (computer == 1 and you == 0):
            print("you win")

        elif (computer == 0 and you == -1):
            print("you lose!")

        elif (computer == 0 and you == 1):
            print("you lose")

        else:
            print("something went wrong")
