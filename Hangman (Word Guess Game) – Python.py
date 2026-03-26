import random

# List of words
words = ["python", "java", "computer", "program", "developer"]

# Random word selection
word = random.choice(words)
guessed_letters = []
attempts = 6

print("Welcome to Hangman Game")

# Game loop
while attempts > 0:
    display_word = ""

    # Display current progress
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word.strip())
    print("Attempts left:", attempts)

    # Check win condition
    if "_" not in display_word:
        print("Congratulations! You guessed the word:", word)
        break

    # User input
    guess = input("Enter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input! Enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in word:
        print("Correct guess")
    else:
        print("Wrong guess")
        attempts -= 1

# Lose condition
if attempts == 0:
    print("\nGame Over! The word was:", word)
