from PyQt5.QtGui import QPainter, QPen
from PyQt5.QtCore import Qt
from BubbleCursor import BubbleCursor

class RopeCursor(BubbleCursor):
    def paint(self, painter):
        if self.closest:
            pen = QPen(Qt.black, 2, Qt.SolidLine)
            painter.setPen(pen)
            painter.drawLine(self.x, self.y, self.closest.x, self.closest.y)
    