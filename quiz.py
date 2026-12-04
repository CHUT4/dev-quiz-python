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
            self.best_score = correct
            print("New best score!")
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
            "best_score": self.best_score,
        }

        try:
            with self.STATE_FILE.open("w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
        except OSError as error:
            print(f"Could not save state.json: {error}")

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

            self.quizzes = quizzes
            self.best_score = data["best_score"]
        except (json.JSONDecodeError, KeyError, TypeError, OSError) as error:
            print(f"Could not load state.json: {error}")
            print("Restoring the default quizzes.")
            self.quizzes = self.get_default_quizzes()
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
