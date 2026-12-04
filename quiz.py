import json
from pathlib import Path


class Quiz:
    def __init__(self, question, choices, answer):
        self.question = question
        self.choices = choices
        self.answer = answer

    def show(self):
        print(f"\n{self.question}")
        for number, choice in enumerate(self.choices, start=1):
            print(f"{number}. {choice}")

    def check_answer(self, answer):
        return answer == self.answer

    def to_dict(self):
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer,
        }


class QuizGame:
    STATE_FILE = Path(__file__).resolve().parent / "state.json"

    def __init__(self):
        self.quizzes = self.get_default_quizzes()
        self.quiz_packs = self.get_default_quiz_packs()
        self.best_score = 0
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
        }

        try:
            with self.STATE_FILE.open("w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            return True
        except OSError as error:
            print(f"Could not save state.json: {error}")
            return False

    def update_best_score(self, score):
        if score <= self.best_score:
            return False

        previous_score = self.best_score
        self.best_score = score
        if not self.save_state():
            self.best_score = previous_score
            return False
        return True

    def delete_quiz_pack(self, index):
        if not 0 <= index < len(self.quiz_packs):
            raise IndexError("Quiz pack index is out of range.")

        deleted_pack = self.quiz_packs.pop(index)
        if not self.save_state():
            self.quiz_packs.insert(index, deleted_pack)
            return False
        return True

    def load_state(self):
        if not self.STATE_FILE.exists():
            return

        try:
            with self.STATE_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)

            quizzes = []
            for item in data["quizzes"]:
                quizzes.append(
                    Quiz(
                        item["question"],
                        item["choices"],
                        item["answer"],
                    )
                )

            quiz_packs = data.get("quiz_packs", self.get_default_quiz_packs())
            if not isinstance(quiz_packs, list) or not all(
                isinstance(pack, dict) for pack in quiz_packs
            ):
                raise TypeError("The quiz_packs value must be a list of objects.")

            self.quizzes = quizzes
            self.quiz_packs = quiz_packs
            self.best_score = data["best_score"]
            if "quiz_packs" not in data:
                self.save_state()
        except (json.JSONDecodeError, KeyError, TypeError, OSError) as error:
            print(f"Could not load state.json: {error}")
            print("Restoring the default quizzes.")
            self.quizzes = self.get_default_quizzes()
            self.quiz_packs = self.get_default_quiz_packs()
            self.best_score = 0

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
