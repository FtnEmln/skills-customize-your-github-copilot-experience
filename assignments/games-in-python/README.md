# 📘 Assignment: Hangman Game

## 🎯 Objective

Build a classic word-guessing game using Python strings, loops, user input, and random selection to practice core programming concepts. 

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Create the data and variables needed to start a game of Hangman.

#### Requirements
Completed program should:

- Store at least five words in a predefined list.
- Randomly select one word from the list.
- Set the number of remaining incorrect guesses to a reasonable fixed value.
- Show a blank progress display with one underscore for each letter in the selected word.

### 🛠️ Implement the Guessing Loop

#### Description
Allow players to repeatedly enter letter guesses and update the game until they win or run out of attempts.

#### Requirements
Completed program should:

- Accept a single-letter guess from the player.
- Reveal every matching letter in the progress display while preserving previously revealed letters.
- Decrease the remaining incorrect guesses when the guess is not in the word.
- Stop when every letter in the word has been revealed or no incorrect guesses remain.
- Display an encouraging win message or a clear lose message that includes the hidden word.
