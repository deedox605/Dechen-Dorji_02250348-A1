import random

def guess_number_game():
    number_to_guess = random.randint(1, 100)
    attempts = 0
    print(" Welcome to the Guess Number Game!")
    print("I'm thinking of a number between 1 and 100.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                print(f" Correct! You guessed the number in {attempts} attempts.")
                break
        except ValueError:
            print("Please enter a valid number!")

guess_number_game()

import random

def rock_paper_scissors():
    choices = ["rock", "paper", "scissors"]
    user_wins = 0
    computer_wins = 0

    print(" Welcome to Rock, Paper, Scissors Game!")
    print("Type 'quit' to stop playing.\n")

    while True:
        user_choice = input("Enter rock, paper, or scissors: ").lower()
        if user_choice == "quit":
            break
        if user_choice not in choices:
            print("Invalid choice! Try again.")
            continue

        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")

        if user_choice == computer_choice:
            print("It's a tie!")
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            print("You win this round!")
            user_wins += 1
        else:
            print("Computer wins this round!")
            computer_wins += 1

        print(f"Score → You: {user_wins} | Computer: {computer_wins}\n")

    print("\n Final Score:")
    print(f"You: {user_wins} | Computer: {computer_wins}")
    print("Thanks for playing!")

rock_paper_scissors()