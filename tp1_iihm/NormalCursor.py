from PyQt5.QtGui import QColor
from PyQt5.QtCore import QRectF
import math

class NormalCursor:
    defaultCol = QColor(255, 255, 0)  # jaune soleil couchant mais pas trop

    def __init__(self, targets):
        self.x = 0
        self.y = 0
        self.size = 30
        self.targets = targets
        self.closest = None

    def move(self, x, y):
        if self.closest:
            self.closest.highlighted = False
        self.x = x
        self.y = y

        for target in self.targets:
            distance = math.sqrt((target.x - self.x)**2 + (target.y - self.y)**2)
            if distance <= target.size / 2:
                self.closest = target
                break
        else:
            self.closest = None

        if self.closest is not None:
            self.closest.highlighted = True
    
    