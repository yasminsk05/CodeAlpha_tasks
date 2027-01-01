
import random

# Words and their questions
questions = {
    "python": "Which programming language is widely used in AI and ML?",
    "computer": "Which electronic device processes data?",
    "program": "What is a set of instructions given to a computer called?",
    "coding": "What is the process of writing computer instructions called?",
    "developer": "What do we call a person who creates software?",
    "algorithm": "What is a step-by-step procedure for solving a problem called?",
    "database": "Where is organized information stored electronically?",
    "internet": "What is the worldwide network connecting computers called?"
}

# Hangman drawing stages
stages = [
    """
     +---+
     |   |
         |
         |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
         |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    =======
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    =======
    """
]

# Select a random word
word = random.choice(list(questions.keys()))

guessed_letters = []
attempts = 6
won = False

print("=" * 35)
print("       WELCOME TO HANGMAN!")
print("=" * 35)

print("\nQuestion:", questions[word])
print("Guess the word one letter at a time.")

# Main game loop
while attempts > 0:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    # Display current hangman stage
    print(stages[6 - attempts])

    print("Word:", display_word)
    print("Attempts remaining:", attempts)
    print("Guessed letters:", guessed_letters)

    # Check whether the player won
    if "_" not in display_word:
        won = True
        break

    # Get player's guess
    guess = input("\nGuess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet!")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    # Check whether the guess is correct
    if guess in word:
        print("Correct guess!")
    else:
        attempts -= 1
        print("Wrong guess!")

# Display final result
if won:
    print("\nCongratulations! You won!")
    print("The word was:", word)

else:
    print(stages[6])
    print("\nGame Over!")
    print("The correct word was:", word)

print("\nThanks for playing Hangman!")


