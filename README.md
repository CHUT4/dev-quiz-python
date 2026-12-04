# 뭐게 Quiz

## Project Overview

A Korean pop-culture quiz project built with Python for Mission 2: Build a
Quiz Game with Python. It includes the required terminal game and an optional
CustomTkinter GUI that is being added screen by screen.

## Quiz Topic

The quizzes focus on K-pop and Korean pop culture because they are topics I
enjoy and want to explore through the game.

## Requirements

- Python 3.10 or higher
- The terminal version uses only the Python standard library.
- The optional GUI requires CustomTkinter and Pillow.

## How to Run the Terminal Version

Open a terminal in this project folder and run:

```powershell
python quiz.py
```

The terminal version starts with five built-in quizzes if there is no saved
`state.json`.

## How to Run the GUI

Install the GUI dependency and start the app:

```powershell
python -m pip install -r requirements.txt
python soriquiz_app.py
```

## Features

- Terminal quiz: play, add, list, and save quizzes; check the best score.
- GUI: bilingual English/Korean main menu with Play, Add, List, Score, and Exit
- GUI: bilingual main menu with consistently sized icons, plus an Add Quiz
  editor prototype with question types, four answer fields, and a quiz details
  dialog. The form is visual only and does not save data yet.
- GUI: bilingual Play Quiz screen prototype with a question card, audio placeholder,
  progress and score display, and selectable answer choices. Gameplay, audio, and
  score tracking are not connected yet.
- The Quiz List and Check Score GUI screens will be added later.
- Five built-in K-pop quiz questions for the terminal game.

## Code Structure

- `Quiz` represents a question, its four choices, and its answer.
- `QuizGame` manages the menu, quizzes, scores, and saved data.
- `SoriQuizApp` displays the optional graphical main menu and routes to the GUI screens.
- `AddQuizFrame` and `PlayQuizFrame` display visual-only GUI prototypes.

## File Structure

```text
.
|-- quiz.py          # Terminal quiz game and data classes
|-- soriquiz_app.py  # CustomTkinter graphical menu and screen prototypes
|-- requirements.txt # GUI dependencies
|-- state.json       # Generated saved quizzes and best score
|-- README.md        # Project overview and instructions
|-- .gitignore       # Files Git should not track
`-- .gitattributes   # Git line-ending settings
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
