# My First project code
import random

dict={"G":1,"g":1,"S":0,"s":0,"W":-1,"w":-1}
reverseDict={1:"Gun",0:"Snake",-1:"Water"}
while True:
    computer=random.choice([1,0,-1])
   
    user=input("Gun(G)\nSnake(S)\nWater(W)\nEnter Your Choice: ")
    try:
        choice=dict[user]
    except KeyError:
        print("Invalid input! Please enter G, S, or W.\n")
        continue
    print(f"You choose {reverseDict[choice]}\nComputer choose {reverseDict[computer]}\n")
    choice2=0
    if(choice==computer):
        print("🤝 It's a Draw!")
    else:
        if (choice==1 and computer==0) or (choice==0 and computer==-1) or (choice==-1 and computer==1):
            print("You WIN (: ")
        elif (choice==1 and computer==-1) or (choice==0 and computer==1) or (choice==-1 and computer==0):
            print("You Loose :( ") 
    play_again=input("\nPress Y to play again Press N to exit: ")
    if play_again.lower()!="y":
        print("Thanks for playing")
        exit()
    print("\n"+"="*40 + "\n")