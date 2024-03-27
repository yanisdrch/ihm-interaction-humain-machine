from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QApplication
import sys
from KeyboardWidget import KeyboardWidget
from Dictionnaire import Dictionnaire

class Editor(QWidget):
    def __init__(self):
        super().__init__()

        self.initUI()
        self.keyboardWidget.newWord.connect(self.handleWordSelection)


    def initUI(self):
        self.layout = QVBoxLayout()
        self.lineEdit = QLineEdit()
        self.keyboardWidget = KeyboardWidget()

        self.layout.addWidget(self.lineEdit)
        self.layout.addWidget(self.keyboardWidget)

        self.setLayout(self.layout)

        self.keyboardWidget.newLetter.connect(self.lineEdit.insert)

    def addWord(self, word):
        self.textEdit.insertPlainText(word + " ")

    def handleWordSelection(self, word):
        self.lineEdit.setText(self.lineEdit.text() + word + ' ')