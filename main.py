from random import randint
from art import logo

Easy_level = 10
Hard_level = 5

def check(user_guess, actual_answer, turns):
    if user_guess > actual_answer:
        print("Too High!")
        return turns - 1
    elif user_guess < actual_answer:
        print("Too Low!")
        return turns - 1
    else:
        print(f"You got it! The answer is {actual_answer}.")

def difficulty():
    chances = input("Choose a difficulty. Type 'easy' or 'hard': ")
    if chances == "easy":
        return Easy_level
    else:
        return Hard_level


def game():
    print(logo)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 to 100 .")
    answer = randint(1, 100)

    turns = difficulty()

    guess = 0
    while guess != answer:
        print(f"You have {turns} attempts to guess the number.")
        guess = int(input("Guess a number: "))
        turns = check(guess, answer, turns)
        if turns == 0:
            print("You run out of guesses, YOU LOSE!!")
            return
        elif guess != answer:
            print("Guess again.")

game()

