# 뭐게 Quiz

## Project Overview

A Korean pop-culture quiz project built with Python for Mission 2: Build a
Quiz Game with Python. It includes the required terminal game and an optional
bilingual CustomTkinter GUI.

## Quiz Topic

The quizzes focus on K-pop and Korean pop culture because they are topics I
enjoy and want to explore through the game.

## Requirements

- Python 3.10 or higher
- The terminal version uses only the Python standard library.
- The optional GUI requires CustomTkinter and Pillow. Pygame is used for
  MP3/WAV playback.

## How to Run the Terminal Version

Open a terminal in this project folder and run:

```powershell
python quiz.py
```

The terminal version starts with five built-in quizzes if there is no saved
`state.json`.

## How to Run the GUI

Install the GUI dependencies and start the app:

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
- GUI: bilingual English/Korean main menu with Play, Add, List, Score, and Exit.
- GUI: bilingual Add Quiz editor lets you add text, audio, and image questions
  to a draft list, then save them as a named collection in `state.json`.
  Selected media files are copied to a quiz-named subfolder in `quiz_media/`.
- GUI: bilingual Play Quiz screen checks answers, plays attached audio or
  displays responsive question images without stretching them, and submits
  named scores to `state.json`.
- GUI: Play Quiz opens a searchable quiz picker using playable collections
  from the Quiz List.
- GUI: bilingual Quiz List shows named collections from `quiz_packs` in
  `state.json`, with search by name, author, or tag. Its details dialog can
  play the collection's questions or confirmation-delete the collection.
- GUI: bilingual Check Score scoreboard ranks submitted results by percentage
  and shows the player name, quiz, and score.
- Five built-in K-pop quiz questions for the terminal game.

## Code Structure

- `Quiz` represents a question, its four choices, and its answer.
- `QuizGame` manages the menu, quizzes, scores, and saved data.
- `SoriQuizApp` displays the graphical main menu and routes to the GUI screens.
- `AddQuizFrame` creates question drafts and saves quiz collections through
  `QuizGame`.
- `PlayQuizFrame` runs built-in or collection questions, plays attached media,
  and saves named score submissions.
- `QuizListFrame` displays and searches saved collections. In Play Quiz mode it
  also lists playable choices and launches the selected quiz.
- `CheckScoreFrame` displays saved scores in a bilingual leaderboard.

## File Structure

```text
.
|-- quiz.py          # Terminal quiz game and data classes
|-- soriquiz_app.py  # CustomTkinter graphical menu and screens
|-- requirements.txt # GUI dependencies
|-- state.json       # Generated quizzes, scores, and best score
|-- quiz_media/      # Quiz-named folders containing copied media files
|-- README.md        # Project overview and instructions
|-- tests/
|   `-- test_quiz_state.py
|-- .gitignore       # Files Git should not track
`-- .gitattributes   # Git line-ending settings
```

## Data File: `state.json`

The game stores `state.json` in the project root using UTF-8 encoding. It
contains a `quizzes` list for the terminal game, a `quiz_packs` list for GUI
collections, a `best_score`, and a `score_records` list. Each question has four
choices and an answer number from 1 to 4. A GUI quiz pack stores its name,
author, tags, questions, and optional cover image. Question audio/images and
cover images are copied into `quiz_media/<quiz-name>/`; JSON stores paths
relative to the project folder. Each submitted score record stores the player
name, score, question total, and quiz name.
Deleting a pack preserves the terminal quiz list, best score, and submitted
score records, and removes its associated media files and quiz folder.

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
  "score_records": [
    {
      "name": "Mina",
      "score": 3,
      "total": 5,
      "quiz_name": "K-Pop Quiz"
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
      "text_color": "#1B352B",
      "questions": [
        {
          "question": "Which group released 'Dynamite'?",
          "choices": ["BTS", "EXO", "TWICE", "NCT"],
          "answer": 1,
          "media_type": "audio",
          "media_path": "quiz_media/Iconic K-Pop & Choice Tracks/question.mp3"
        }
      ],
      "cover_path": "quiz_media/Iconic K-Pop & Choice Tracks/cover.png"
    }
  ],
  "best_score": 3
}
```

If `state.json` is missing, the game uses its built-in quizzes. If it is
invalid or cannot be read, the game reports the problem and restores the
defaults. When an older `state.json` has no `quiz_packs` key, the game adds
the three default collections while preserving its existing questions and score.
