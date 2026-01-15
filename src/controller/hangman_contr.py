from src.sentences.hangman_sent import Sentence


class Controller:
    def __init__(self):
        self._repo = Sentence()

    def add(self, sentence):
        """
    Adds a new sentence to the repository.

    :param sentence: str - The sentence to be added.
    :return: None
    """
        self._repo.add(sentence)

    def won(self):
        """
            Checks if the player has won the game.

            :return: bool - True if the player has won, False otherwise.
            """
        if self._repo._normal.strip() == self._repo._codified.strip():
            return True
        return False

    def check(self, letter):
        """
            Checks if a letter is in the sentence and updates the codified sentence.

            :param letter: str - The letter to be checked.
            :return: bool - True if the letter is in the sentence, False otherwise.
            """
        ok = 0
        sentence, codified = self._repo.sentence()
        for old_letter in range(len(sentence)):
            if sentence[old_letter] == letter:
                codified = codified[:old_letter] + letter + codified[old_letter+1:]
                ok = 1

        if ok == 1:
            self._repo.set(codified)
            return True
        else:
            return False
    def clean(self):
        """
           Cleans the current sentence and codified sentence.

           :return: None
           """
        self._repo.clean()
    def show(self):
        """
            Returns the current sentence.

            :return: str - The current sentence.
            """
        return self._repo._normal
    def play_hangman(self):
        """
            Returns the current codified sentence.

            :return: str - The current codified sentence.
            """
        return self._repo._codified

    def start(self):
        """
            Starts a new game of hangman.

            :return: None
            """
        self._repo.hangman()