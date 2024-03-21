from PyQt5.QtCore import QPoint
from Reconnaisseur import resample
from Mot import Mot
from collections import defaultdict

class Dictionnaire:
    def __init__(self, filename: str, keyboardWidget, d: int):
        self.words = defaultdict(dict)  # Initialize as a dictionary of dictionaries
        with open(filename, 'r') as f:
            for line in f:
                word = line.strip()
                stroke = keyboardWidget.wordToStroke(word, d)  # Calculate stroke for word
                first_letter = word[0] if word else ''  # Get the first letter of the word
                self.words[first_letter][word] = stroke  # Add word and stroke to dictionary

    def print_words(self):
        for first_letter in self.words:
            for word in self.words[first_letter]:
                print(f"Word: {word}")

    def items(self):
        return self.words.items()

    def items_starting_with(self, letter):
        return self.words[letter].items()