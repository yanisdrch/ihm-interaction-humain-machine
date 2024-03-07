from PyQt5.QtCore import QRect

class Key:
    def __init__(self, x, y, width, height, symbol):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.symbol = symbol
        self.rect = QRect(x, y, width, height)
    
    def isOver(self, pos):
        is_over = self.rect.contains(pos)
        return is_over