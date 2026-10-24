import random

number_to_guess = random.randint(1, 100)
chances = 2
guess = 0

print("""
Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100.
""")

while chances != 1 or 2 or 3:
    chances = input("""
Please select the difficulty level:
1. Easy (10 chances)
2. Medium (5 chances)
3. Hard (3 chances)

Enter your choice: """)

    if chances == "1":
        chances = 10
        print("Great you selected the Easy difficulty Level.")
        break
    elif chances == "2":
        chances == 5
        print("Great you selected the Medium difficulty Level.")
        break
    elif chances == "3":
        chances = 3
        print("Great you selected the Hard difficuly Level.")
        break
    else:
        print("selected difficulty is not valid.")

print(f"You have {chances} chances to guess the number.")
while chances > 0 and guess != number_to_guess:
    guess = int(input("Guess the number: "))
    if guess == number_to_guess:
        print("Great you guessed the number!")
        break
    elif guess <= -1 or guess >= 101:
        print("guess is not in range of the number to guess")
        print(f"You have {chances} left")
    else:
        chances = chances -1
        print(f"guessed number is not correct.\n You have {chances} left.")
    if guess > number_to_guess:
        print("lower")
    else:
        print("higher")
if chances == 0:
    print("you did not guess the number.")