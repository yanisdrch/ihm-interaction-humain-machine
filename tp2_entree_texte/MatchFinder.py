from PyQt5.QtCore import QThread, pyqtSignal
from Reconnaisseur import find_best_match

class MatchFinder(QThread):
    matchFound = pyqtSignal(str)

    def __init__(self, user_stroke, dictionary):
        super().__init__()
        self.user_stroke = user_stroke
        self.dictionary = dictionary

    def run(self):
        best_match = find_best_match(self.user_stroke, self.dictionary)
        self.matchFound.emit(best_match) 