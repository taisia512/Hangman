from src.controller.hangman_contr import Controller
from src.sentences.hangman_sent import RepoError


class UIError(Exception):
    pass


class UI:
    def __init__(self):
        self._controller = Controller()
        self._hangman = "hangman"
        self._i = 0

    def play(self):
        while True:
            try:
                print("\n1. Add a sentence")
                print("2. Play Hangman")
                print("3. Exit")

                option = input("> ")

                if option == "1":
                    sentence = input("Insert sentence here: ")
                    self._controller.add(sentence)

                elif option == "2":
                    self._controller.start()
                    self._i = 0
                    sentence = self._controller.play_hangman()

                    self.loop_hangman(sentence)

                elif option == "3":
                    print("Goodbye!")
                    break

                else:
                    print("Invalid option!")

            except RepoError as e:
                print(e)

    def loop_hangman(self, sentence):
        while self._i < 7:
            try:
                if self._controller.won():
                    print("YOU WON!")
                    print(f"The sentence was: {self._controller.show()}")
                    self._controller.clean()
                    break

                print("This is the coded sentence: " + sentence)
                choice = input("Choose a letter: ").strip()
                if len(choice) != 1 or not choice.isalpha():
                    raise UIError("Invalid input! Please enter a single letter.")
                else:
                    if self._controller.check(choice):
                        sentence = self._controller.play_hangman()
                    else:
                        self._i += 1
                        print(f"Incorrect! You have {7 - self._i} attempts left.")
                        print(self._hangman[:self._i])

                if self._i == 7:
                    print("YOU LOST!")
                    print(f"The sentence was: {self._controller.show()}")
                    self._controller.clean()
                    break

            except UIError as e:
                print(e)



