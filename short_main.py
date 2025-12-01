import random


dict = {"G": 1, "g": 1, "S": 0, "s": 0, "W": -1, "w": -1}
reverseDict = {1: "Gun", 0: "Snake", -1: "Water"}
score=0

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
    elif computer-choice==1 or computer-choice==-2:
        print("🎉 You WIN! :)")
        score+=1
        with open("hiScore.txt","w") as f:
            f.write(str(score))
    else:
        print("😞 You LOSE!")

    play_again = input("\nPress Y to Play Again or N to Exit: ")
    if play_again.lower() != 'y':
        with open("hiScore.txt") as f:
            print(f.read())
        print("Thanks for playing!")

        break
    print("\n" + "="*30 + "\n")