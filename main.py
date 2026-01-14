import random
options=["rock","paper","scissors"]
user_choice=input("choose rock,paper,scissors")
computer_choice=random.choice(options)
print("chose:",user_choice)
print("computer chose:",computer_choice)
if user_choice==computer_choice:
    print("its a tie")
elif user_choice=="rock" and computer_choice=="scissors":
    print("rock smashes scissors! YOU WIN!")
elif user_choice=="paper" and computer_choice=="rock":
    print("paper covers the rock! YOU WIN!")
elif user_choice=="scissors" and computer_choice=="paper":
    print("scissors cut paper! YOU WIN!")
else:
    print("YOU LOSE!!!")