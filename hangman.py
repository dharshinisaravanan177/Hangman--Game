
word = "APPLE"
guessed_letters = []
incorrect_attempts = 0
max_attempts = 6

print("===== HANGMAN GAME =====")
print("\nGuess the hidden word!\n")

while True:
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word.strip())

    print(f"Incorrect attempts: {incorrect_attempts}/{max_attempts}")

    guess = input("\nEnter a letter: ").upper()

    if guess in guessed_letters:
        print("\nAlready guessed! Try another letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("\nCorrect guess!\n")
    else:
        incorrect_attempts += 1
        print("\nIncorrect guess!")
        print(f"\nRemaining attempts: {max_attempts - incorrect_attempts}")

    if all(letter in guessed_letters for letter in word):
        print("\nCongratulations! You guessed the word!")
        print("\n===== YOU WIN =====")
        break

    if incorrect_attempts == max_attempts:
        print("\n===== YOU LOSE =====")
        print("The word was:", word)
        break

    print("\nContinue guessing...\n")