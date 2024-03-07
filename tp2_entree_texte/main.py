from KeyboardWidget import KeyboardWidget
from Dictionnaire import Dictionnaire
import sys
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QApplication
from Editor import Editor

if __name__ == '__main__':
    import sys
    app = QApplication(sys.argv)
    editor = Editor()
    editor.show()
    sys.exit(app.exec_())