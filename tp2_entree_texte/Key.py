from PyQt5.QtCore import QRect, pyqtSignal, QObject
from PyQt5.QtGui import QMouseEvent

class Key(QObject):
    clicked = pyqtSignal()

    def __init__(self, x, y, width, height, symbol):
        super().__init__()
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.symbol = symbol
        self.rect = QRect(x, y, width, height)
    
    def isOver(self, pos):
        return self.rect.contains(pos)