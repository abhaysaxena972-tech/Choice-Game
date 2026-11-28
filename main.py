import random

choices = ["Snake", "Water","Gun"]
user = input("Enter a Snake, Water, Gun")
computer = random.choices(choices)
print("you chose: ", user)
print("computer chose: ", computer)

if user == computer:
    print("it is a draw")
elif user == "Snake" and computer == "Water":
    print("You Win")
elif user == "Water" and computer == "Gun":
    print("You Win")
elif user == "gun" and computer == "Snake":
    print("you win")
else :
    print("Computer Win")