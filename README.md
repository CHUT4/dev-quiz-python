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

## Run Tests

Run the quiz-state tests with Python's built-in `unittest` runner:

```powershell
python -m unittest discover -s tests
```

## Features

- Terminal quiz: play, add, list, and save quizzes; check the best score.
- GUI: bilingual English/Korean main menu with Play, Add, List, Score, and Exit
- GUI: bilingual main menu with consistently sized icons, plus an Add Quiz
  editor prototype with question types, four answer fields, and a quiz details
  dialog. The form is visual only and does not save data yet.
- GUI: bilingual Play Quiz screen loads saved questions, checks selected answers,
  tracks the session score, and saves a new best score to `state.json`. Audio
  playback is not connected.
- GUI: bilingual Quiz List shows named collections from `quiz_packs` in
  `state.json`. Its details dialog has Play, Back, and confirmation-protected
  Delete Quiz actions. Starting a collection is not connected yet.
- GUI: bilingual Check Score scoreboard prototype with podium and additional
  rankings. Its displayed names and scores are sample data; saved quiz scores
  are not connected to this screen yet.
- Five built-in K-pop quiz questions for the terminal game.

## Code Structure

- `Quiz` represents a question, its four choices, and its answer.
- `QuizGame` manages the menu, quizzes, scores, and saved data.
- `SoriQuizApp` displays the optional graphical main menu and routes to the GUI screens.
- `AddQuizFrame` is a visual-only prototype; `PlayQuizFrame` runs quizzes and
  saves new best scores through `QuizGame`.
- `QuizListFrame` displays saved collections and uses `QuizGame` to persist deletions.
- `CheckScoreFrame` displays the bilingual sample scoreboard.

## File Structure

```text
.
|-- quiz.py          # Terminal quiz game and data classes
|-- soriquiz_app.py  # CustomTkinter graphical menu and screen prototypes
|-- requirements.txt # GUI dependencies
|-- state.json       # Generated saved quizzes and best score
|-- README.md        # Project overview and instructions
|-- tests/
|   `-- test_quiz_state.py
|-- .gitignore       # Files Git should not track
`-- .gitattributes   # Git line-ending settings
```

## Data File: `state.json`

The game stores `state.json` in the project root using UTF-8 encoding. It
contains a `quizzes` list, a `quiz_packs` list for the GUI collection cards,
and a `best_score`. Each quiz has a question, four choices, and an answer
number from 1 to 4. Each quiz pack stores its bilingual name, author, tags, and
cover style. Deleting a pack updates only `quiz_packs`, preserving the quiz
questions and best score.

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
  "quiz_packs": [
    {
      "name": {
        "en": "Iconic K-Pop & Choice Tracks",
        "ko": "아이코닉 K-Pop & 추천곡"
      },
      "author": "뭐게 Quiz Editorial",
      "tags": {
        "en": ["K-Pop", "Guess the Song", "Idol Group"],
        "ko": ["K-Pop", "노래 맞히기", "아이돌"]
      },
      "mark": "K-POP",
      "color": "#C8E7D7",
      "text_color": "#1B352B"
    }
  ],
  "best_score": 0
}
```

If `state.json` is missing, the game uses its built-in quizzes. If it is
invalid or cannot be read, the game reports the problem and restores the
defaults. When an older `state.json` has no `quiz_packs` key, the game adds
the three default collections while preserving its existing questions and score.
