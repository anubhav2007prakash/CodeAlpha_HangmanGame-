import random


# The game uses exactly 5 predefined words.
WORDS = ["apple", "banana", "orange", "grape", "mango"]

# The player can make up to 6 incorrect guesses.
MAX_INCORRECT_GUESSES = 6


def show_current_word(secret_word, guessed_letters):
    """Return the word with guessed letters shown and missing letters as underscores."""
    display = []

    # Check every letter in the secret word.
    for letter in secret_word:
        if letter in guessed_letters:
            display.append(letter)
        else:
            display.append("_")

    # Add spaces between letters so the word is easier to read.
    return " ".join(display)


def play_round():
    """Play one round of Hangman."""
    secret_word = random.choice(WORDS)
    guessed_letters = []
    remaining_attempts = MAX_INCORRECT_GUESSES

    print("\nWelcome to Hangman!")
    print("Guess the word one letter at a time.")

    # Keep playing while the player still has attempts left.
    while remaining_attempts > 0:
        current_word = show_current_word(secret_word, guessed_letters)

        print("\nWord:", current_word)
        print("Guessed letters:", ", ".join(guessed_letters) if guessed_letters else "None")
        print("Remaining attempts:", remaining_attempts)

        guess = input("Enter one letter: ").lower().strip()

        # Make sure the player enters exactly one alphabet letter.
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one letter.")
            continue

        # Do not count repeated guesses as incorrect guesses.
        if guess in guessed_letters:
            print("You already guessed that letter. Try a different one.")
            continue

        guessed_letters.append(guess)

        # Check if the guessed letter is in the secret word.
        if guess in secret_word:
            print("Good guess!")
        else:
            remaining_attempts -= 1
            print("Incorrect guess.")

        # If there are no underscores left, the player guessed the full word.
        current_word = show_current_word(secret_word, guessed_letters)
        if "_" not in current_word:
            print("\nWord:", current_word)
            print("Congratulations! You guessed the word!")
            return

    # This runs when the player has no attempts left.
    print("\nGame over! You ran out of attempts.")
    print("The correct word was:", secret_word)


def main():
    """Start the game and ask the player if they want to play again."""
    while True:
        play_round()

        play_again = input("\nDo you want to play again? (y/yes to continue): ").lower().strip()

        if play_again == "y" or play_again == "yes":
            print("Starting a new game...")
        else:
            print("Thanks for playing Hangman!")
            break


if __name__ == "__main__":
    main()
