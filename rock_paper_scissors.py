"""
Rock, Paper, Scissors Game
==========================
Mini Project - Python Programming Course
Institute  : Besant Technologies
Trainer    : Ms. Venkat
Student    : Siddarth Patil
Date       : April 2026
GitHub     : https://github.com/siddarthgouda/Mini-Project-Rock-Paper-Scissors-Game

Game Rules:
-----------
  1. Rock     vs Scissors  →  Rock wins
  2. Paper    vs Rock      →  Paper wins
  3. Scissors vs Paper     →  Scissors win
  4. Same     vs Same      →  Tie
"""

import random


def display_welcome():
    """Display the welcome banner."""
    print("=" * 45)
    print("   Welcome to Rock, Paper, Scissors Game!  ")
    print("=" * 45)
    print("  Enter 'rock', 'paper', or 'scissors'")
    print("  Type  'exit'  to quit the game")
    print("-" * 45)


def get_computer_choice():
    """Randomly select the computer's choice."""
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)


def determine_winner(user_choice, computer_choice):
    """
    Compare user choice against computer choice and return the result.

    Returns:
        str: 'tie', 'user', or 'computer'
    """
    if user_choice == computer_choice:
        return "tie"

    winning_combinations = {
        "rock":     "scissors",   # rock beats scissors
        "paper":    "rock",       # paper beats rock
        "scissors": "paper",      # scissors beat paper
    }

    if winning_combinations[user_choice] == computer_choice:
        return "user"
    else:
        return "computer"


def print_result(user_choice, computer_choice, result):
    """Display the round result in a readable format."""
    print(f"\n  You chose    : {user_choice.capitalize()}")
    print(f"  Computer chose: {computer_choice.capitalize()}")
    print()

    if result == "tie":
        print("  Result : It is a Tie! 🤝")
    elif result == "user":
        print("  Result : You Win! 🎉")
    else:
        print("  Result : Computer Wins! 🤖")

    print("-" * 45)


def play_game():
    """Main game loop."""
    display_welcome()

    wins   = 0
    losses = 0
    ties   = 0

    while True:
        user_input = input("\n  Your choice: ").strip().lower()

        # Exit condition
        if user_input == "exit":
            print("\n" + "=" * 45)
            print("  Thanks for playing! Goodbye! 👋")
            print(f"  Final Score → Wins: {wins}  Losses: {losses}  Ties: {ties}")
            print("=" * 45)
            break

        # Input validation
        if user_input not in ["rock", "paper", "scissors"]:
            print("  ⚠  Invalid choice! Please enter rock, paper, or scissors.")
            continue

        # Get computer choice and determine winner
        computer_choice = get_computer_choice()
        result = determine_winner(user_input, computer_choice)
        print_result(user_input, computer_choice, result)

        # Update score
        if result == "user":
            wins += 1
        elif result == "computer":
            losses += 1
        else:
            ties += 1

        print(f"  Score → Wins: {wins}  Losses: {losses}  Ties: {ties}")


# ----- Entry Point -----
if __name__ == "__main__":
    play_game()
