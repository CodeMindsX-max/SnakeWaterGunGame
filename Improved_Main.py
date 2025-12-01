# Improved version of code with the help of chatGPT
import random

dict = {"G": 1, "g": 1, "S": 0, "s": 0, "W": -1, "w": -1}
reverseDict = {1: "Gun", 0: "Snake", -1: "Water"}

while True:
    computer = random.choice([1, 0, -1])

    user = input("Gun(G)\nSnake(S)\nWater(W)\nEnter Your Choice: ")

    if user not in dict:
        print("❌ Invalid input! Please enter G, S, or W.\n")
        continue

    choice = dict[user]
    print(f"\nYou chose: {reverseDict[choice]}")
    print(f"Computer chose: {reverseDict[computer]}\n")

    if choice == computer:
        print("🤝 It's a Draw!")
    elif (choice == 1 and computer == 0) or (choice == 0 and computer == -1) or (choice == -1 and computer == 1):
        print("🎉 You WIN! :)")
    else:
        print("😞 You LOSE!")

    play_again = input("\nPress Y to Play Again or N to Exit: ")
    if play_again.lower() != 'y':
        print("Thanks for playing!")
        break
    print("\n" + "="*30 + "\n")