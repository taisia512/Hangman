from random import randint


class RepoError(Exception):
    pass


class Sentence:
    def __init__(self):
        self._sentence = {}
        self._contor = 0
        self._normal = ''
        self._codified = ''
        self.load()

    def sentence(self):
        """
                Returns the current normal and codified sentences.

                :return: tuple - (str, str) The normal and codified sentences.
                """
        return self._normal, self._codified

    def load(self):
        """
                Loads sentences from the 'sentences.txt' file into the repository.

                :return: None
                """
        with open("sentences.txt", "r") as file:
            for line in file:
                self._sentence[self._contor] = line.strip()
                self._contor += 1
    def set(self, sentence):
        """
                Sets the codified sentence.

                :param sentence: str - The codified sentence to be set.
                :return: None
                """
        self._codified = sentence
    def save(self):
        """
                Saves the sentences to the 'sentences.txt' file.

                :return: None
                """
        with open("sentences.txt", "w") as file:
            for sentence in self._sentence.values():
                file.write(sentence + "\n")

    def clean(self):
        """
                Cleans the current normal and codified sentences.

                :return: None
                """
        self._normal = ''
        self._codified = ''

    def hangman(self):
        """
                Initializes a new game of hangman by selecting a random sentence and codifying it.

                :return: None
                """
        guess = randint(0, self._contor - 1)
        self._normal = self._sentence[guess]
        self._codified = ''

        for word in self._normal.split():
            if len(word) > 2:
                self._codified += word[0] + "_" * (len(word) - 2) + word[-1]
            else:
                self._codified += word
            self._codified += " "

        self._codified = self._codified.strip()

    def add(self, sentence):
        """
                Adds a new sentence to the repository.

                :param sentence: str - The sentence to be added.
                :return: None
                :raises RepoError: If the sentence is invalid or already exists.
                """
        if len(sentence.split()) < 2 or sentence in self._sentence.values():
            raise RepoError("Invalid")
        for words in sentence.split():
            if len(words) < 2:
                raise RepoError("Invalid")
        self._sentence[self._contor] = sentence
        self.save()