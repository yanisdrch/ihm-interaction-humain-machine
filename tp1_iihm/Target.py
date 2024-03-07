from PyQt5.QtGui import QPainter, QBrush, QColor, QPen
from PyQt5.QtCore import Qt


class Target:
    default_color = QColor(0, 0, 255)
    highlight_color =  QColor(255,0,0)  
    to_select_color = QColor(0, 255, 0) 

    def __init__(self, x=0, y=0, size=0, to_select=False, highlighted=False):
        self.x = x
        self.y = y
        self.size = size
        self.to_select = False
        self.highlighted = False

    def paint(self, painter):

        # print(f"self.to_select : {self.to_select}")

        if self.highlighted:
            color = self.highlight_color
        elif self.to_select:
            color = self.to_select_color
        else:
            color = self.default_color

        painter.setPen(QPen(Qt.black, 1))
        painter.setBrush(QBrush(color))
        painter.drawEllipse(self.x - (self.size // 2), self.y - (self.size // 2), self.size, self.size)