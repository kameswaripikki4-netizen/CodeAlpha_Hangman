import random

def hangman():
    # List of words to guess
    words = ["python", "hangman", "programming", "challenge", "developer"]
    word = random.choice(words)
    guessed = set()
    attempts = 6
    word_progress = ["_"] * len(word)

    print("Welcome to Hangman!")
    print("Try to guess the word one letter at a time.")
    print("You have", attempts, "wrong attempts allowed.\n")

    while attempts > 0 and "_" in word_progress:
        print("Word: ", " ".join(word_progress))
        print("Guessed letters:", " ".join(sorted(guessed)))
        print("Attempts left:", attempts)

        guess = input("Enter a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("Please enter a single letter.\n")
            continue

        if guess in guessed:
            print("You already guessed that letter!\n")
            continue

        guessed.add(guess)

        if guess in word:
            for i, letter in enumerate(word):
                if letter == guess:
                    word_progress[i] = guess
            print("Good guess!\n")
        else:
            attempts -= 1
            print("Wrong guess!\n")

    if "_" not in word_progress:
        print("Congratulations! You guessed the word:", word)
    else:
        print("Game Over! The word was:", word)

# Run the game
hangman()
