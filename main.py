"""
Project 02: Number Guessing Game & Word Counter
Python 3.10+

Features:
1. Number guessing game (1 to 100) with attempt counter and score.
2. Word counter that reads sample.txt and displays the 10 most common words.
"""

import random
import string
from collections import Counter


# -------------------- NUMBER GUESSING GAME --------------------

def play_game():
    """Play one round of the number guessing game."""
    secret_number = random.randint(1, 100)  # Pick once before the loop
    max_attempts = 10
    attempts = 0
    score = 100

    print("\n========== NUMBER GUESSING GAME ==========")
    print("I have selected a number between 1 and 100.")
    print(f"You have {max_attempts} valid attempts.")
    print("Scoring: Start with 100 points; lose 10 points for each wrong guess.")

    while attempts < max_attempts:
        user_input = input("\nEnter your guess (1-100): ").strip()

        # Check that the input is a whole number.
        try:
            guess = int(user_input)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if guess < 1 or guess > 100:
            print("Please enter a number from 1 to 100.")
            continue

        attempts += 1

        if guess == secret_number:
            print(f"Correct! You guessed the number in {attempts} attempt(s).")
            print(f"Your final score: {score}/100")
            return score

        score = max(0, score - 10)

        if guess > secret_number:
            print("Too high!")
        else:
            print("Too low!")

        print(f"Attempts used: {attempts}/{max_attempts}")
        print(f"Current score: {score}/100")

    print("\nYou have used all your attempts.")
    print(f"The secret number was {secret_number}.")
    print("Your final score: 0/100")
    return 0


# -------------------- WORD COUNTER --------------------

def count_words(path="sample.txt"):
    """Read a text file and return its word-frequency Counter."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()
    except FileNotFoundError:
        print(f"\nFile not found: {path}")
        print("Make sure sample.txt is saved in the same folder as main.py.")
        return None
    except OSError as error:
        print(f"\nUnable to read the file: {error}")
        return None

    # Remove punctuation, split into words, and count each word.
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()
    return Counter(words)


def show_word_count():
    """Display total words, unique words, and the top 10 words."""
    print("\n========== WORD COUNTER ==========")
    file_path = input("Enter text file name (press Enter for sample.txt): ").strip()
    if not file_path:
        file_path = "sample.txt"

    counts = count_words(file_path)

    if counts is None:
        return

    if not counts:
        print("The file is empty or contains no words.")
        print("Total words: 0")
        print("Unique words: 0")
        return

    print("\n---------- WORD COUNT RESULTS ----------")
    print(f"Total words : {sum(counts.values())}")
    print(f"Unique words: {len(counts)}")
    print("\nTop 10 most common words:")
    print("--------------------------------")
    print(f"{'WORD':<20}{'COUNT':>8}")
    print("--------------------------------")

    for word, frequency in counts.most_common(10):
        print(f"{word:<20}{frequency:>8}")

    print("--------------------------------")
    print("Note: Common words such as 'the', 'and', and 'is' may appear frequently.")


# -------------------- MAIN MENU --------------------

def main():
    """Show the menu and let the user choose a tool."""
    best_score = 0

    while True:
        print("\n======================================")
        print("       NUMBER GAME & WORD COUNTER")
        print("======================================")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a Text File")
        print("3. Quit")
        print("--------------------------------------")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            round_score = play_game()
            if round_score > best_score:
                best_score = round_score
                print(f"New best score: {best_score}/100")
            else:
                print(f"Best score so far: {best_score}/100")

            replay = input("\nWould you like to play another round? (y/n): ").strip().lower()
            if replay == "y":
                continue
            elif replay == "n":
                print("Returning to the main menu...")

        elif choice == "2":
            show_word_count()

        elif choice == "3":
            print(f"\nThanks for using the program! Best score: {best_score}/100")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
