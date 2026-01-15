import unittest
from unittest.mock import patch
from src.sentences.hangman_sent import Sentence, RepoError


class TestSentence(unittest.TestCase):
    def setUp(self):
        self.sentence = Sentence()
        self.sentence._sentence = {0: "HELLO WORLD", 1: "PYTHON IS FUN"}
        self.sentence._contor = 2

    def test_load_sentences(self):
        self.assertEqual(len(self.sentence._sentence), 2)
        self.assertIn("HELLO WORLD", self.sentence._sentence.values())

    @patch("sentence.randint", return_value=0)  # Mock randint to always return 0
    def test_hangman_coding(self, mock_randint):
        self.sentence.hangman()
        normal = self.sentence._normal
        codified = self.sentence._codified

        self.assertEqual(normal, "HELLO WORLD")
        self.assertEqual(codified, "H___O W___D")  # Codified form

    def test_add_sentence(self):
        new_sentence = "TESTING THIS GAME"
        self.sentence.add(new_sentence)
        self.assertIn(new_sentence, self.sentence._sentence.values())

        with self.assertRaises(RepoError):
            self.sentence.add("TOO SHORT")

    def test_clean(self):
        self.sentence._normal = "HELLO WORLD"
        self.sentence._codified = "H___O W___D"
        self.sentence.clean()

        self.assertEqual(self.sentence._normal, "")
        self.assertEqual(self.sentence._codified, "")

