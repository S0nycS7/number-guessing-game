# Number Guessing Game

## Description

Number Guessing Game is a simple console game written in Python.

The player chooses the starting and the ending number. The program generates a number within that range. Then, the player tries to guess the number and receives hints after each incorrect attempt.

## Features

- Custom number range
- Random number generation
- Input validation
- Support for negative numbers
- Hints after incorrect guesses
- Attempt counter
- Option to play again

## How to Run

1. Make sure Python is installed on your computer.
2. Open the `number_guess_game` folder.
3. Run `guess_number.py` in your IDE.

## How to Play

1. The player enters the starting number.
2. The player enters the ending number.
3. The player enters a guess.
4. The program gives a hint: "That's too high, try again" or "That's too low, try again".
5. The player continues to try until they guess the number.
6. The program shows the number of attempts and asks if the player wants to play again.

## Example

```text
       Welcome to number guessing game.
I'm thinking of a number between two numbers. Enter the starting number
1
Enter the ending number
100
Enter your guess
50
That's too high, try again
25
That's too high, try again
15
That's too high, try again
10
That's too low, try again
13
That's too low, try again
14
Congratulations, you win in 6 attempts. Do you want to play again?
Yes                                No
```

## How It Works

The program uses several functions to handle different tasks:

- `is_valid_to_from()` checks whether the input is an integer
- `get_num_from()` gets the starting number and checks the input
- `get_num_to(num_from)` gets the ending number and checks that it is not less than the starting number
- `is_valid(x, num_from, num_to)` checks whether the input is an integer within the selected range
- `get_number(num_from, num_to)` gets the player's guess and checks the input

## Technologies

- Python
- Module `random` for generating random numbers

## What I Learned

While working on this project, I learned how to:
- write functions
- check the input
- work with negative numbers

I practiced:
- `while` loops
- `if/elif/else` conditional statements