from PyQt5.QtGui import QColor
from PyQt5.QtCore import QRectF
import math

class BubbleCursor:
    defaultCol = QColor(255, 255, 0)  # jaune soleil couchant mais pas trop

    def __init__(self, targets):
        self.x = 0
        self.y = 0
        self.size = 30
        self.targets = targets
        self.closest = None
    
    def paint(self, painter):
        painter.setBrush(self.defaultCol)
        painter.drawEllipse(QRectF(self.x - self.size, self.y - self.size, self.size * 2, self.size * 2))

    def move(self, x, y):
        
        if self.closest:
            self.closest.highlighted = False
        self.x = x
        self.y = y

        min_distance = float('inf')
        for target in self.targets:
            distance = math.sqrt((target.x - self.x)**2 + (target.y - self.y)**2) - (target.size/2)
            if distance < min_distance:
                min_distance = distance
                self.closest = target

        if self.closest is not None:
            self.closest.highlighted = True
            self.size = min_distance 
    
    