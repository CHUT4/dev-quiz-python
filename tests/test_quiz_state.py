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
        self.state_file = Path(self.temp_dir.name) / "state.json"
        state_file_patch = patch.object(QuizGame, "STATE_FILE", self.state_file)
        state_file_patch.start()
        self.addCleanup(state_file_patch.stop)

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


if __name__ == "__main__":
    unittest.main()
