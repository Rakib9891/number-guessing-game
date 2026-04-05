# Number Guessing Game 

A CLI-based number guessing game where the computer randomly selects a number and you have to guess it within a limited number of attempts.

# Project URL
https://roadmap.sh/projects/number-guessing-game

## How to Play
1. Run the game
2. Select a difficulty level
3. Guess the number between 1 and 100
4. Win by guessing the correct number before running out of attempts
5. Minimum attempts is the highscore for every lever


## Difficulty Levels

| Level  | Attempts |
|--------|----------|
| Easy   | 10       |
| Medium | 5        |
| Hard   | 3        |

## Features

- 3 difficulty levels
- Timer to track how long it takes to guess
- Hint system when you are halfway through attempts
- Highscore tracking per difficulty level
- Play multiple rounds

## Requirements

- Python 3.x

## Run
```bash
python number_guessing_game.py
```

## Project Structure
```
number_guessing_game/
├── number_guessing_game.py
├── .gitignore
└── README.md
```