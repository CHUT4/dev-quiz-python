# Python Quiz Game

## Project Overview

A terminal-based quiz game built with Python for Mission 2: Build a Quiz Game
with Python. The game has a menu to play quizzes, add a quiz, list saved
quizzes, check the best score, and exit.

## Quiz Topic

The quizzes focus on Python and basic IT. I chose this topic to review the
programming concepts I am learning while building the game.

## Requirements

- Python 3.10 or higher
- No third-party packages

## How to Run

Open a terminal in this project folder and run:

```powershell
python quiz.py
```

The program starts with five built-in quizzes if there is no saved `state.json`.

## Features

- Play the saved quizzes and see the result
- Add a quiz with four choices
- List saved quizzes
- Check the best score
- Save quizzes and the best score between runs
- Use the default quizzes if `state.json` is missing or invalid
- Validate numeric input and handle Ctrl+C or end-of-input safely

## Code Structure

- `Quiz` represents a question, its four choices, and its answer.
- `QuizGame` manages the menu, quizzes, scores, and saved data.

## File Structure

```text
.
|-- quiz.py       # Quiz classes and game program
|-- state.json    # Generated saved quizzes and best score
|-- README.md     # Project overview and instructions
|-- .gitignore    # Files Git should not track
`-- .gitattributes
```

## Data File: `state.json`

The game stores `state.json` in the project root using UTF-8 encoding. It
contains a `quizzes` list and a `best_score`. Each quiz has a question, four
choices, and an answer number from 1 to 4.

Example:

```json
{
  "quizzes": [
    {
      "question": "Which keyword defines a Python function?",
      "choices": ["class", "def", "function", "make"],
      "answer": 2
    }
  ],
  "best_score": 0
}
```

If `state.json` is missing, the game uses its built-in quizzes. If it is
invalid or cannot be read, the game reports the problem and restores the
defaults.
