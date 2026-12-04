import json
import os
import re
import shutil
import tempfile
import uuid
from pathlib import Path


class QuizMediaCleanupError(Exception):
    pass


class Quiz:
    def __init__(
        self,
        question,
        choices,
        answer,
        media_type="text",
        media_path=None,
    ):
        self.question = question
        self.choices = choices
        self.answer = answer
        self.media_type = media_type
        self.media_path = media_path

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["question"],
            data["choices"],
            data["answer"],
            data.get("media_type", "text"),
            data.get("media_path"),
        )

    def show(self):
        print(f"\n{self.question}")
        for number, choice in enumerate(self.choices, start=1):
            print(f"{number}. {choice}")

    def check_answer(self, answer):
        return answer == self.answer

    def to_dict(self):
        quiz_data = {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer,
        }
        if self.media_type != "text":
            quiz_data["media_type"] = self.media_type
        if self.media_path is not None:
            quiz_data["media_path"] = self.media_path
        return quiz_data


class QuizGame:
    PROJECT_DIR = Path(__file__).resolve().parent
    STATE_FILE = PROJECT_DIR / "state.json"
    MEDIA_DIR = PROJECT_DIR / "quiz_media"

    def __init__(self):
        self.quizzes = self.get_default_quizzes()
        self.quiz_packs = self.get_default_quiz_packs()
        self.best_score = 0
        self.score_records = []
        self.load_state()

    def get_default_quizzes(self):
        return [
            Quiz(
                "Which South Korean group released 'Dynamite' in 2020?",
                ["BLACKPINK", "BTS", "EXO", "SEVENTEEN"],
                2,
            ),
            Quiz(
                "Which girl group debuted in 2016 with 'Whistle' and 'Boombayah'?",
                ["Red Velvet", "TWICE", "BLACKPINK", "ITZY"],
                3,
            ),
            Quiz(
                "Who performed the 2012 hit 'Gangnam Style'?",
                ["PSY", "G-Dragon", "Taeyang", "Rain"],
                1,
            ),
            Quiz(
                "Which group released the song 'Gee' in 2009?",
                ["Girls' Generation (SNSD)", "Wonder Girls", "KARA", "2NE1"],
                1,
            ),
            Quiz(
                "What does 'K-pop' stand for?",
                ["Korean pop", "Karaoke pop", "Korean popular dance", "Korea pop songs"],
                1,
            ),
        ]

    def get_default_quiz_packs(self):
        return [
            {
                "name": {
                    "en": "Iconic K-Pop & Choice Tracks",
                    "ko": "아이코닉 K-Pop & 추천곡",
                },
                "author": "뭐게 Quiz Editorial",
                "tags": {
                    "en": ["K-Pop", "Guess the Song", "Idol Group"],
                    "ko": ["K-Pop", "노래 맞히기", "아이돌"],
                },
                "mark": "K-POP",
                "color": "#C8E7D7",
                "text_color": "#1B352B",
            },
            {
                "name": {
                    "en": "Soloists & K-Drama OST Ballads",
                    "ko": "솔로 & K-드라마 OST 발라드",
                },
                "author": "Minji / @seoulbeats",
                "tags": {
                    "en": ["OST", "Ballad", "Soloist"],
                    "ko": ["OST", "발라드", "솔로"],
                },
                "mark": "OST",
                "color": "#F9D8C1",
                "text_color": "#5D341D",
            },
            {
                "name": {
                    "en": "K-Indie & Hongdae Bands",
                    "ko": "K-인디 & 홍대 밴드",
                },
                "author": "Joon / @hongdaelive",
                "tags": {
                    "en": ["K-Indie", "Band", "Acoustic"],
                    "ko": ["K-인디", "밴드", "어쿠스틱"],
                },
                "mark": "INDIE",
                "color": "#D8DDF2",
                "text_color": "#343B68",
            },
        ]

    def show_menu(self):
        print("\n================================")
        print(" My Quiz Game")
        print("================================")
        print("1. Play Quiz")
        print("2. Add Quiz")
        print("3. Quiz List")
        print("4. Check Score")
        print("5. Exit")
        print("================================")

    def get_number(self, prompt, minimum, maximum):
        while True:
            try:
                value = input(prompt).strip()
                if not value:
                    print("Invalid input. The value cannot be empty.")
                    continue

                number = int(value)
                if minimum <= number <= maximum:
                    return number

                print(f"Invalid input. Enter a number from {minimum} to {maximum}.")
            except ValueError:
                print(f"Invalid input. Enter a number from {minimum} to {maximum}.")
            except (KeyboardInterrupt, EOFError):
                print("\nExiting safely...")
                self.save_state()
                raise SystemExit

    def play_quiz(self):
        if not self.quizzes:
            print("\nThere are no quizzes yet.")
            return

        correct = 0
        for quiz in self.quizzes:
            quiz.show()
            answer = self.get_number("Choose 1-4: ", 1, 4)
            if quiz.check_answer(answer):
                print("Correct!")
                correct += 1
            else:
                print(f"Wrong. The correct answer is {quiz.answer}.")

        print(f"\nResult: {correct}/{len(self.quizzes)} correct")
        if correct > self.best_score:
            if self.update_best_score(correct):
                print("New best score!")
        else:
            self.save_state()

    def add_quiz(self):
        try:
            question = input("Enter the question: ").strip()
            if not question:
                print("The question cannot be empty.")
                return

            choices = []
            for number in range(1, 5):
                choice = input(f"Enter choice {number}: ").strip()
                if not choice:
                    print("A choice cannot be empty.")
                    return
                choices.append(choice)

            answer = self.get_number("Enter the correct answer number (1-4): ", 1, 4)
            self.quizzes.append(Quiz(question, choices, answer))
            self.save_state()
            print("Quiz added successfully.")
        except (KeyboardInterrupt, EOFError):
            print("\nExiting safely...")
            self.save_state()
            raise SystemExit

    def show_quiz_list(self):
        if not self.quizzes:
            print("\nThere are no quizzes yet.")
            return

        print("\nSaved quizzes:")
        for number, quiz in enumerate(self.quizzes, start=1):
            print(f"{number}. {quiz.question}")

    def check_score(self):
        if self.best_score == 0:
            print("\nNo quiz has been played yet.")
        else:
            print(f"\nBest score: {self.best_score}")

    def save_state(self):
        data = {
            "quizzes": [quiz.to_dict() for quiz in self.quizzes],
            "quiz_packs": self.quiz_packs,
            "best_score": self.best_score,
            "score_records": self.score_records,
        }

        temporary_path = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=self.STATE_FILE.parent,
                prefix=".state-",
                suffix=".tmp",
                delete=False,
            ) as file:
                temporary_path = Path(file.name)
                json.dump(data, file, ensure_ascii=False, indent=4)
            os.replace(temporary_path, self.STATE_FILE)
            return True
        except OSError as error:
            print(f"Could not save state.json: {error}")
            return False
        finally:
            if temporary_path is not None:
                try:
                    temporary_path.unlink(missing_ok=True)
                except OSError as error:
                    print(f"Could not remove temporary state file: {error}")

    def update_best_score(self, score):
        if score <= self.best_score:
            return False

        previous_score = self.best_score
        self.best_score = score
        if not self.save_state():
            self.best_score = previous_score
            return False
        return True

    def submit_score(self, name, score, total, quiz_name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("A player name is required.")
        if (
            not isinstance(score, int)
            or isinstance(score, bool)
            or not isinstance(total, int)
            or isinstance(total, bool)
            or total < 1
            or not 0 <= score <= total
        ):
            raise ValueError("Score must be between zero and the total questions.")
        if not isinstance(quiz_name, str) or not quiz_name.strip():
            raise ValueError("A quiz name is required.")

        record = {
            "name": name.strip(),
            "score": score,
            "total": total,
            "quiz_name": quiz_name.strip(),
        }
        previous_best = self.best_score
        self.score_records.append(record)
        self.best_score = max(self.best_score, score)
        if not self.save_state():
            self.score_records.pop()
            self.best_score = previous_best
            return False
        return True

    def create_quiz_pack(
        self,
        name,
        author,
        tags,
        questions,
        cover_source=None,
    ):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("A quiz pack name is required.")
        if not isinstance(author, str) or not author.strip():
            raise ValueError("A quiz pack author is required.")
        if not isinstance(questions, list) or not questions:
            raise ValueError("A quiz pack must contain at least one question.")
        if not isinstance(tags, list) or not all(
            isinstance(tag, str) for tag in tags
        ):
            raise ValueError("Quiz tags must be a list of text values.")

        for question in questions:
            if (
                not isinstance(question, dict)
                or not isinstance(question.get("question"), str)
                or not question["question"].strip()
                or not isinstance(question.get("choices"), list)
                or len(question["choices"]) != 4
                or not all(
                    isinstance(choice, str) and choice.strip()
                    for choice in question["choices"]
                )
                or not isinstance(question.get("answer"), int)
                or not 1 <= question["answer"] <= 4
            ):
                raise ValueError("Each question needs text, four choices, and one answer.")
            if question.get("media_type", "text") not in ("text", "audio", "image"):
                raise ValueError("Unsupported question media type.")
            if (
                question.get("media_type", "text") != "text"
                and not question.get("media_source")
            ):
                raise ValueError("A media file is required for this question.")

        copied_assets = []
        quiz_media_dir = self._get_quiz_media_dir(name)
        try:
            saved_questions = []
            for question in questions:
                media_type = question.get("media_type", "text")
                media_path = None
                if media_type != "text":
                    source_path = question.get("media_source")
                    if not source_path:
                        raise ValueError("A media file is required for this question.")
                    media_path = self._copy_media_asset(
                        source_path,
                        media_type,
                        quiz_media_dir,
                    )
                    copied_assets.append(media_path)

                saved_questions.append(
                    Quiz(
                        question["question"].strip(),
                        [choice.strip() for choice in question["choices"]],
                        question["answer"],
                        media_type,
                        media_path,
                    ).to_dict()
                )

            cover_path = None
            if cover_source:
                cover_path = self._copy_media_asset(
                    cover_source,
                    "cover",
                    quiz_media_dir,
                )
                copied_assets.append(cover_path)

            colors = (
                ("#C8E7D7", "#1B352B"),
                ("#F9D8C1", "#5D341D"),
                ("#D8DDF2", "#343B68"),
            )
            color, text_color = colors[len(self.quiz_packs) % len(colors)]
            pack = {
                "name": {"en": name.strip(), "ko": name.strip()},
                "author": author.strip(),
                "tags": {"en": tags, "ko": tags},
                "mark": name.strip()[:6].upper(),
                "color": color,
                "text_color": text_color,
                "questions": saved_questions,
            }
            if cover_path is not None:
                pack["cover_path"] = cover_path

            self.quiz_packs.append(pack)
            if not self.save_state():
                self.quiz_packs.pop()
                self._remove_media_assets(copied_assets)
                return False
            return True
        except (OSError, ValueError):
            self._remove_media_assets(copied_assets)
            raise

    def get_quiz_pack_questions(self, index):
        if not 0 <= index < len(self.quiz_packs):
            raise IndexError("Quiz pack index is out of range.")
        return [
            Quiz.from_dict(question)
            for question in self.quiz_packs[index].get("questions", [])
        ]

    def resolve_media_path(self, media_path):
        project_dir = self.PROJECT_DIR.resolve()
        resolved_path = (project_dir / media_path).resolve()
        if not resolved_path.is_relative_to(project_dir):
            raise ValueError("Media paths must stay inside the project folder.")
        return resolved_path

    def _get_quiz_media_dir(self, quiz_name):
        folder_name = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", quiz_name)
        folder_name = folder_name.strip(" .")[:100].rstrip(" .")
        if not folder_name:
            folder_name = "quiz"

        reserved_names = {
            "CON",
            "PRN",
            "AUX",
            "NUL",
        }
        reserved_names.update(f"COM{number}" for number in range(1, 10))
        reserved_names.update(f"LPT{number}" for number in range(1, 10))
        if folder_name.upper().split(".")[0] in reserved_names:
            folder_name = f"_{folder_name}"

        media_dir = self.MEDIA_DIR / folder_name
        suffix = 2
        while media_dir.exists():
            media_dir = self.MEDIA_DIR / f"{folder_name}-{suffix}"
            suffix += 1
        return media_dir

    def _copy_media_asset(self, source_path, media_type, quiz_media_dir):
        extensions = {
            "audio": {".mp3", ".wav"},
            "image": {".jpg", ".jpeg", ".png"},
            "cover": {".jpg", ".jpeg", ".png"},
        }
        source = Path(source_path).expanduser().resolve()
        if not source.is_file():
            raise FileNotFoundError(f"Media file not found: {source}")
        if source.suffix.lower() not in extensions[media_type]:
            raise ValueError(f"Unsupported {media_type} file format: {source.suffix}")

        quiz_media_dir.mkdir(parents=True, exist_ok=True)
        destination = quiz_media_dir / f"{uuid.uuid4().hex}{source.suffix.lower()}"
        try:
            shutil.copy2(source, destination)
        except OSError:
            try:
                destination.unlink(missing_ok=True)
            except OSError as error:
                print(f"Could not remove incomplete copied media file: {error}")
            try:
                quiz_media_dir.rmdir()
            except OSError as error:
                print(f"Could not remove empty quiz media folder: {error}")
            raise
        return destination.relative_to(self.PROJECT_DIR).as_posix()

    def _remove_media_assets(self, media_paths):
        media_files = set()
        media_directories = set()
        errors = []
        media_root = self.MEDIA_DIR.resolve()
        for media_path in media_paths:
            try:
                resolved_path = self.resolve_media_path(media_path)
                if not resolved_path.is_relative_to(media_root):
                    raise ValueError("Media paths must stay inside quiz_media.")
                relative_path = resolved_path.relative_to(media_root)
                if len(relative_path.parts) > 1:
                    media_directories.add(media_root / relative_path.parts[0])
                else:
                    media_files.add(resolved_path)
            except (OSError, ValueError) as error:
                print(f"Could not remove copied media file: {error}")
                errors.append(error)

        for media_dir in media_directories:
            try:
                if media_dir.exists():
                    shutil.rmtree(media_dir)
            except OSError as error:
                print(f"Could not remove quiz media folder: {error}")
                errors.append(error)

        for media_file in media_files:
            try:
                media_file.unlink(missing_ok=True)
            except OSError as error:
                print(f"Could not remove copied media file: {error}")
                errors.append(error)
        return errors

    def delete_quiz_pack(self, index):
        if not 0 <= index < len(self.quiz_packs):
            raise IndexError("Quiz pack index is out of range.")

        deleted_pack = self.quiz_packs.pop(index)
        if not self.save_state():
            self.quiz_packs.insert(index, deleted_pack)
            return False

        media_paths = []
        cover_path = deleted_pack.get("cover_path")
        if cover_path:
            media_paths.append(cover_path)
        questions = deleted_pack.get("questions", [])
        if isinstance(questions, list):
            media_paths.extend(
                question["media_path"]
                for question in questions
                if isinstance(question, dict) and question.get("media_path")
            )
        if self._remove_media_assets(media_paths):
            raise QuizMediaCleanupError(
                "The quiz was deleted, but some media could not be removed."
            )
        return True

    def load_state(self):
        if not self.STATE_FILE.exists():
            return

        try:
            with self.STATE_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)

            quizzes = []
            for item in data["quizzes"]:
                quizzes.append(Quiz.from_dict(item))

            quiz_packs = data.get("quiz_packs", self.get_default_quiz_packs())
            if not isinstance(quiz_packs, list) or not all(
                isinstance(pack, dict) for pack in quiz_packs
            ):
                raise TypeError("The quiz_packs value must be a list of objects.")
            for pack in quiz_packs:
                pack_questions = pack.get("questions", [])
                if not isinstance(pack_questions, list):
                    raise TypeError("Quiz pack questions must be stored as a list.")
                for question in pack_questions:
                    Quiz.from_dict(question)

            score_records = data.get("score_records", [])
            if not isinstance(score_records, list):
                raise TypeError("Score records must be stored as a list.")
            for record in score_records:
                if (
                    not isinstance(record, dict)
                    or not isinstance(record.get("name"), str)
                    or not record["name"].strip()
                    or not isinstance(record.get("quiz_name"), str)
                    or not record["quiz_name"].strip()
                    or not isinstance(record.get("score"), int)
                    or isinstance(record.get("score"), bool)
                    or not isinstance(record.get("total"), int)
                    or isinstance(record.get("total"), bool)
                    or record["total"] < 1
                    or not 0 <= record["score"] <= record["total"]
                ):
                    raise TypeError("A score record is invalid.")

            self.quizzes = quizzes
            self.quiz_packs = quiz_packs
            self.best_score = data["best_score"]
            self.score_records = score_records
            if "quiz_packs" not in data:
                self.save_state()
        except (json.JSONDecodeError, KeyError, TypeError, OSError) as error:
            print(f"Could not load state.json: {error}")
            print("Restoring the default quizzes.")
            self.quizzes = self.get_default_quizzes()
            self.quiz_packs = self.get_default_quiz_packs()
            self.best_score = 0
            self.score_records = []

    def run(self):
        while True:
            self.show_menu()
            choice = self.get_number("Choose: ", 1, 5)

            if choice == 1:
                self.play_quiz()
            elif choice == 2:
                self.add_quiz()
            elif choice == 3:
                self.show_quiz_list()
            elif choice == 4:
                self.check_score()
            elif choice == 5:
                self.save_state()
                print("Goodbye!")
                break


if __name__ == "__main__":
    game = QuizGame()
    game.run()
