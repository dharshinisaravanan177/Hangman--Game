🎮 Hangman Game Using Python

1. Introduction:
        The Hangman Game is a simple and interactive word-guessing game developed using the Python programming language. It is a beginner-friendly project designed to demonstrate basic Python programming concepts.
        In this game, the computer selects a secret word, and the player must identify the word by guessing one letter at a time. The player has a maximum of six incorrect guesses to find the correct word.
        The game continues until the player successfully guesses the complete word or uses all six incorrect attempts.

2. Project Objective:
The main objectives of this project are:
       - To develop an interactive word-guessing game using Python.
       - To understand basic programming concepts.
       - To improve logical thinking and problem-solving skills.
       - To implement loops and conditional statements.
       - To understand string manipulation and user input.
       - To create a simple entertainment application.

3. Project Overview:
        The Hangman Game works based on a hidden word selected by the computer.
        Initially, the word is displayed using underscores. The player enters a letter to guess the hidden word.
        If the guessed letter is correct, it is displayed in its correct position. If the guessed letter is incorrect, the number of remaining attempts decreases.The player wins by identifying all the letters before running out of attempts.

4. Technologies Used:
        Technology| Description.
        Python| Programming language.
        VS Code| Code editor.
        GitHub| Project storage and submission.
        Terminal| Program execution.

5. Features of the Project:
     1. Random Word Selection: The computer selects a word for the player to guess.
     2. Letter Guessing: The player enters one letter at a time.
     3. Limited Attempts: The player gets a maximum of six incorrect guesses.
     4. Correct Guess Display: Correctly guessed letters are displayed in their appropriate positions.
     5. Incorrect Guess Tracking: Incorrect guesses reduce the remaining attempts.
     6. Winning Condition: The player wins after guessing all the letters correctly.
     7. Losing Condition: The game ends when the player uses all six incorrect attempts.
     8. Interactive Gameplay: The player interacts with the game through the terminal.

6. Working Principle:
      The game follows these steps:
          1. Start the game.
          2. Select a secret word.
          3. Display the hidden word using underscores.
          4. Ask the player to enter a letter.
          5. Check whether the entered letter is present in the word.
          6. If correct, update the displayed word.
          7. If incorrect, decrease the remaining attempts.
          8. Repeat the process until the player wins or loses.
          9. Display the final result.
          10. End the game.

7. Algorithm:
          1. Start.
          2. Import the required Python modules.
          3. Select a secret word.
          4. Initialize the incorrect guess counter to zero.
          5. Display underscores representing the hidden word.
          6. Get a letter from the player.
          7. Check whether the letter is present in the secret word.
          8. If the letter is correct, reveal its position.
          9. Otherwise, increase the incorrect guess counter.
          10. Check whether all letters have been guessed.
          11. If all letters are guessed, display "You Win".
          12. If six incorrect guesses are reached, display "You Lose".
          13. Stop.

8. Python Concepts Used:
          - Variables: Store the secret word, guessed letters and attempts.
          - Strings: Represent and manipulate words.
          - Lists: Store guessed letters.
          - Loops: Repeat the guessing process.
          - Conditional Statements: Check correct and incorrect guesses.
          - User Input: Receive letters from the player.
          - Random Module: Select a random word.

9. How to Run the Project:
        Follow these steps:
          1. Install Python on your computer.
          2. Download the project files from GitHub.
          3. Open Visual Studio Code.
          4. Open the project folder.
          5. Open the terminal.
          6. Execute the following command:
               python hangman.py
          7. Enter a letter when prompted.
          8. Continue guessing until you win or lose.

10. Sample Output:

===== HANGMAN GAME =====

Guess the hidden word!

Word: _ _ _ _ _
Incorrect attempts: 0/6

Enter a letter: A

Correct guess!

Word: A _ _ _ _

Enter a letter: Z

Incorrect guess!

Remain

Conclusion:
            The Hangman Game is a simple and interactive game developed using the Python programming language. Through this project, we learned important Python concepts such as variables, strings, lists, loops, conditional statements and user input.
The game allows players to guess a hidden word within a maximum of six incorrect attempts. It displays the correct and incorrect guesses and announces whether the player wins or loses.
