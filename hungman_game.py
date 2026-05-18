import random

# Step 1: Predefined word list
words = ["apple", "chair", "table", "house", "plant"]

# Step 2: Select a random word
word = random.choice(words)

# Step 3: Create a list to display guessed letters
guessed_word = ["_"] * len(word)

# Step 4: Set attempts
attempts = 6

print("Welcome to Hangman Game!")

# Step 5: Game loop
while attempts > 0 and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    print("Attempts left:", attempts)

    guess = input("Enter a letter: ").lower()

    # Check if input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid letter.")
        continue

    # Step 6: Check if guess is correct
    if guess in word:
        print("Correct guess!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        print("Wrong guess!")
        attempts -= 1

# Step 7: Result
if "_" not in guessed_word:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over! The word was:", word)