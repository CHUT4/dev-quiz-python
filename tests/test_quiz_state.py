import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from quiz import QuizGame


class QuizPackDeletionTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        project_dir = Path(self.temp_dir.name)
        self.state_file = project_dir / "state.json"
        patches = (
            patch.object(QuizGame, "PROJECT_DIR", project_dir),
            patch.object(QuizGame, "STATE_FILE", self.state_file),
            patch.object(QuizGame, "MEDIA_DIR", project_dir / "quiz_media"),
        )
        for state_patch in patches:
            state_patch.start()
            self.addCleanup(state_patch.stop)

        self.game = QuizGame()
        self.game.best_score = 3
        self.assertTrue(self.game.save_state())

    def test_delete_quiz_pack_persists_removal_and_keeps_quizzes_and_score(self):
        deleted_pack_name = self.game.quiz_packs[0]["name"]["en"]

        self.assertTrue(self.game.delete_quiz_pack(0))

        with self.state_file.open(encoding="utf-8") as file:
            saved_state = json.load(file)
        self.assertEqual(len(saved_state["quiz_packs"]), 2)
        self.assertNotEqual(
            saved_state["quiz_packs"][0]["name"]["en"], deleted_pack_name
        )
        self.assertEqual(len(saved_state["quizzes"]), 5)
        self.assertEqual(saved_state["best_score"], 3)

    def test_delete_quiz_pack_removes_its_media_folder(self):
        image_source = Path(self.temp_dir.name) / "cover.png"
        image_source.write_bytes(b"quiz media")
        questions = [
            {
                "question": "Question?",
                "choices": ["A", "B", "C", "D"],
                "answer": 1,
                "media_type": "image",
                "media_source": str(image_source),
            }
        ]
        self.assertTrue(
            self.game.create_quiz_pack(
                "Media Quiz",
                "Alex",
                [],
                questions,
                str(image_source),
            )
        )

        pack_index = len(self.game.quiz_packs) - 1
        pack = self.game.quiz_packs[pack_index]
        media_folder = self.game.resolve_media_path(
            pack["questions"][0]["media_path"]
        ).parent
        self.assertTrue(media_folder.is_dir())
        self.assertEqual(len(list(media_folder.iterdir())), 2)

        self.assertTrue(self.game.delete_quiz_pack(pack_index))

        self.assertFalse(media_folder.exists())
        with self.state_file.open(encoding="utf-8") as file:
            saved_state = json.load(file)
        self.assertEqual(len(saved_state["quiz_packs"]), 3)

    def test_failed_delete_save_keeps_pack_media(self):
        image_source = Path(self.temp_dir.name) / "question.png"
        image_source.write_bytes(b"quiz media")
        questions = [
            {
                "question": "Question?",
                "choices": ["A", "B", "C", "D"],
                "answer": 1,
                "media_type": "image",
                "media_source": str(image_source),
            }
        ]
        self.assertTrue(
            self.game.create_quiz_pack(
                "Media Quiz",
                "Alex",
                [],
                questions,
            )
        )
        pack_index = len(self.game.quiz_packs) - 1
        media_path = self.game.quiz_packs[pack_index]["questions"][0][
            "media_path"
        ]
        media_file = self.game.resolve_media_path(media_path)
        media_folder = media_file.parent
        self.game.STATE_FILE = Path(self.temp_dir.name)

        with patch("builtins.print"):
            self.assertFalse(self.game.delete_quiz_pack(pack_index))

        self.assertTrue(media_file.is_file())
        self.assertTrue(media_folder.is_dir())

    def test_failed_save_restores_quiz_pack_in_memory(self):
        original_packs = self.game.quiz_packs.copy()
        self.game.STATE_FILE = Path(self.temp_dir.name)

        with patch("builtins.print"):
            self.assertFalse(self.game.delete_quiz_pack(0))

        self.assertEqual(self.game.quiz_packs, original_packs)

    def test_delete_quiz_pack_rejects_out_of_range_indexes(self):
        with self.assertRaises(IndexError):
            self.game.delete_quiz_pack(len(self.game.quiz_packs))
        with self.assertRaises(IndexError):
            self.game.delete_quiz_pack(-1)

    def test_existing_state_without_packs_uses_default_collections(self):
        legacy_state = {
            "quizzes": [quiz.to_dict() for quiz in self.game.quizzes],
            "best_score": 2,
        }
        self.state_file.write_text(
            json.dumps(legacy_state),
            encoding="utf-8",
        )

        loaded_game = QuizGame()

        self.assertEqual(len(loaded_game.quiz_packs), 3)
        self.assertEqual(len(loaded_game.quizzes), 5)
        self.assertEqual(loaded_game.best_score, 2)
        self.assertEqual(loaded_game.score_records, [])
        with self.state_file.open(encoding="utf-8") as file:
            migrated_state = json.load(file)
        self.assertIn("quiz_packs", migrated_state)


class BestScoreTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.state_file = Path(self.temp_dir.name) / "state.json"
        state_file_patch = patch.object(QuizGame, "STATE_FILE", self.state_file)
        state_file_patch.start()
        self.addCleanup(state_file_patch.stop)
        self.game = QuizGame()

    def test_update_best_score_persists_record_without_changing_other_data(self):
        original_quizzes = [quiz.to_dict() for quiz in self.game.quizzes]
        original_packs = self.game.quiz_packs.copy()

        self.assertTrue(self.game.update_best_score(4))

        with self.state_file.open(encoding="utf-8") as file:
            saved_state = json.load(file)
        self.assertEqual(saved_state["best_score"], 4)
        self.assertEqual(saved_state["quizzes"], original_quizzes)
        self.assertEqual(saved_state["quiz_packs"], original_packs)
        self.assertEqual(QuizGame().best_score, 4)

    def test_update_best_score_skips_scores_that_do_not_beat_record(self):
        self.game.best_score = 3

        with patch.object(self.game, "save_state") as save_state:
            self.assertFalse(self.game.update_best_score(3))
            self.assertFalse(self.game.update_best_score(2))

        save_state.assert_not_called()
        self.assertEqual(self.game.best_score, 3)

    def test_failed_best_score_save_restores_previous_record(self):
        self.game.best_score = 2

        with patch.object(self.game, "save_state", return_value=False):
            self.assertFalse(self.game.update_best_score(5))

        self.assertEqual(self.game.best_score, 2)


class ScoreRecordTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.state_file = Path(self.temp_dir.name) / "state.json"
        state_file_patch = patch.object(QuizGame, "STATE_FILE", self.state_file)
        state_file_patch.start()
        self.addCleanup(state_file_patch.stop)
        self.game = QuizGame()

    def test_submit_score_persists_player_and_quiz_details(self):
        self.assertTrue(
            self.game.submit_score("  Mina  ", 3, 5, "K-Pop Quiz")
        )

        loaded_game = QuizGame()
        self.assertEqual(
            loaded_game.score_records,
            [
                {
                    "name": "Mina",
                    "score": 3,
                    "total": 5,
                    "quiz_name": "K-Pop Quiz",
                }
            ],
        )
        self.assertEqual(loaded_game.best_score, 3)

    def test_lower_score_is_kept_without_replacing_best_score(self):
        self.game.submit_score("Mina", 4, 5, "Quiz A")
        self.game.submit_score("Jin", 2, 5, "Quiz B")

        self.assertEqual(len(self.game.score_records), 2)
        self.assertEqual(self.game.best_score, 4)

    def test_failed_save_rolls_back_record_and_best_score(self):
        with patch.object(self.game, "save_state", return_value=False):
            self.assertFalse(
                self.game.submit_score("Mina", 4, 5, "K-Pop Quiz")
            )

        self.assertEqual(self.game.score_records, [])
        self.assertEqual(self.game.best_score, 0)

    def test_submit_score_rejects_invalid_values(self):
        invalid_submissions = (
            (" ", 1, 2, "Quiz"),
            ("Mina", -1, 2, "Quiz"),
            ("Mina", 3, 2, "Quiz"),
            ("Mina", 1, 0, "Quiz"),
            ("Mina", 1, 2, " "),
        )
        for submission in invalid_submissions:
            with self.subTest(submission=submission):
                with self.assertRaises(ValueError):
                    self.game.submit_score(*submission)


class QuizPackCreationTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        project_dir = Path(self.temp_dir.name)
        self.state_file = project_dir / "state.json"
        patches = (
            patch.object(QuizGame, "PROJECT_DIR", project_dir),
            patch.object(QuizGame, "STATE_FILE", self.state_file),
            patch.object(QuizGame, "MEDIA_DIR", project_dir / "quiz_media"),
        )
        for state_patch in patches:
            state_patch.start()
            self.addCleanup(state_patch.stop)
        self.game = QuizGame()

    def test_create_quiz_pack_saves_questions_and_copies_media(self):
        audio_source = Path(self.temp_dir.name) / "preview.mp3"
        image_source = Path(self.temp_dir.name) / "question.png"
        cover_source = Path(self.temp_dir.name) / "cover.png"
        audio_source.write_bytes(b"audio sample")
        image_source.write_bytes(b"image sample")
        cover_source.write_bytes(b"image sample")
        questions = [
            {
                "question": "Which group released Dynamite?",
                "choices": ["BTS", "EXO", "TWICE", "NCT"],
                "answer": 1,
                "media_type": "audio",
                "media_source": str(audio_source),
            },
            {
                "question": "Which group is shown?",
                "choices": ["BTS", "EXO", "TWICE", "NCT"],
                "answer": 2,
                "media_type": "image",
                "media_source": str(image_source),
            }
        ]

        self.assertTrue(
            self.game.create_quiz_pack(
                "K-Pop Hits",
                "Alex",
                ["K-Pop"],
                questions,
                str(cover_source),
            )
        )

        pack_index = len(self.game.quiz_packs) - 1
        pack = self.game.quiz_packs[pack_index]
        question_media = self.game.resolve_media_path(
            pack["questions"][0]["media_path"]
        )
        image_media = self.game.resolve_media_path(
            pack["questions"][1]["media_path"]
        )
        cover_media = self.game.resolve_media_path(pack["cover_path"])
        self.assertTrue(question_media.is_file())
        self.assertTrue(image_media.is_file())
        self.assertTrue(cover_media.is_file())
        self.assertEqual(
            question_media.parent,
            self.game.MEDIA_DIR / "K-Pop Hits",
        )
        self.assertEqual(image_media.parent, question_media.parent)
        self.assertEqual(cover_media.parent, question_media.parent)
        self.assertEqual(question_media.read_bytes(), b"audio sample")
        self.assertEqual(image_media.read_bytes(), b"image sample")
        self.assertEqual(cover_media.read_bytes(), b"image sample")
        self.assertEqual(
            self.game.get_quiz_pack_questions(pack_index)[0].media_type,
            "audio",
        )
        self.assertEqual(
            self.game.get_quiz_pack_questions(pack_index)[1].media_type,
            "image",
        )

        loaded_game = QuizGame()
        self.assertEqual(len(loaded_game.get_quiz_pack_questions(pack_index)), 2)
        self.assertEqual(len(loaded_game.quizzes), 5)

    def test_failed_pack_save_rolls_back_pack_and_copied_media(self):
        audio_source = Path(self.temp_dir.name) / "preview.wav"
        audio_source.write_bytes(b"audio sample")
        original_packs = self.game.quiz_packs.copy()
        questions = [
            {
                "question": "Question?",
                "choices": ["A", "B", "C", "D"],
                "answer": 1,
                "media_type": "audio",
                "media_source": str(audio_source),
            }
        ]

        with patch.object(self.game, "save_state", return_value=False):
            self.assertFalse(
                self.game.create_quiz_pack(
                    "Test Pack",
                    "Alex",
                    [],
                    questions,
                )
            )

        self.assertEqual(self.game.quiz_packs, original_packs)
        self.assertEqual(list(self.game.MEDIA_DIR.iterdir()), [])

    def test_create_quiz_pack_rejects_invalid_question_data(self):
        with self.assertRaises(ValueError):
            self.game.create_quiz_pack(
                "Invalid Pack",
                "Alex",
                [],
                [
                    {
                        "question": "Question?",
                        "choices": ["Only one"],
                        "answer": 1,
                    }
                ],
            )


if __name__ == "__main__":
    unittest.main()
