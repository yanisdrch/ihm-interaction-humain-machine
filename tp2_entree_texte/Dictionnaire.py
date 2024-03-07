from PyQt5.QtCore import QPoint
from Reconnaisseur import resample
from Mot import Mot

class Dictionnaire:
    def __init__(self, filename: str, keyboardWidget, d: int):
        self.words = {}  # Initialize as a dictionary
        with open(filename, 'r') as f:
            for line in f:
                word = line.strip()
                stroke = keyboardWidget.wordToStroke(word, d)  # Calculate stroke for word
                self.words[word] = stroke  # Add word and stroke to dictionary
   
    def print_words(self):
        for word in self.words:
            print(f"Word: {word}")

    def items(self):
        return self.words.items()