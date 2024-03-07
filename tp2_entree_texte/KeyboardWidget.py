import json
from PyQt5.QtWidgets import QWidget
from PyQt5.QtGui import QPainter, QPen, QFont
from PyQt5.QtCore import Qt, QSize
from Key import Key
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtGui import QColor
from PyQt5.QtGui import QCursor
from PyQt5.QtCore import QPoint
from Mot import Mot
from Dictionnaire import Dictionnaire
import time
from Reconnaisseur import *
import MatchFinder

class KeyboardWidget(QWidget):

    newLetter = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.setMouseTracking(True)
        self.loadLayout()
        self.trace = []
        self.last_stroke = []
        self.mouse_pressed = False
        self.visual_stroke = []
        self.dictionnaire = Dictionnaire('mots.txt', self, 25)
        self.match_finders = [] 
        self.sample_rate = 30
        self.sample_rate_it = 0
        newLetter = pyqtSignal(str)
        newWord = pyqtSignal(str)
        

    def loadLayout(self):
        with open('layout.json', 'r') as f:
            layout = json.load(f)

        self.keyWidth = layout['keyWidth']
        self.keyHeight = layout['keyHeight']
        self.keySpacing = layout['keySpacing']
        self.nbReco = layout['nbReco']

        self.keys = []
        for key in layout['keys']:
            x = key['x'] * (self.keyWidth + self.keySpacing)
            y = key['y'] * (self.keyHeight + self.keySpacing)
            width = key['width'] * self.keyWidth
            height = self.keyHeight
            self.keys.append(Key(x, y, width, height, key['symbol']))
        
        self.adjustSize()

    def mousePressEvent(self, event):
        self.mouse_pressed = True
        self.last_stroke = [event.pos()]
        self.visual_stroke = [event.pos()]  # Start a new visual stroke
        self.press_time = time.time()  # Record the time when mouse is pressed

    def mouseMoveEvent(self, event):
        if self.mouse_pressed:
            # Si self.sample_rate_it est un multiple de self.sample_rate, on ajoute le point à la trace
            if self.sample_rate_it % self.sample_rate == 0:
                self.last_stroke.append(event.pos())
                self.visual_stroke.append(event.pos())  # Add the current point to the visual stroke
            self.sample_rate_it += 1
        self.update()  # Redraw the widget regardless of whether the mouse button is pressed
        
    def mouseReleaseEvent(self, event):
        self.mouse_pressed = False
        release_time = time.time()  # Record the time when mouse is released

        # If the mouse was pressed and released quickly, treat it as a key press
        if release_time - self.press_time < 0.2:  # Adjust the time threshold as needed
            for key in self.keys:
                if key.isOver(event.pos()):
                    self.newLetter.emit(key.symbol)
                    break

        else:
            print("Stroke finished:", self.last_stroke)
            print("Nombre de points dans la dernière stroke:", len(self.last_stroke))
            best_match = find_best_match(self.last_stroke, self.dictionnaire)
            print("Best match:", best_match)
            

        self.visual_stroke = []
        self.update()
    
    def handleMatchFinderFinished(self):
        sender = self.sender()
        self.match_finders.remove(sender)

    def handleMatchFound(self, best_match):
        print("Best match:", best_match)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setPen(QPen(Qt.black, 1))

        mouse_pos = self.mapFromGlobal(QCursor.pos()) 
        mouse_pos = QPoint(round(mouse_pos.x()), round(mouse_pos.y())) 

        for key in self.keys:
            if key.isOver(mouse_pos):
                painter.setBrush(QColor(200, 200, 200))
            else:
                painter.setBrush(QColor(255, 255, 255))

            painter.drawRect(key.rect)
            painter.setFont(QFont('Arial', 10))
            painter.drawText(key.rect, Qt.AlignCenter, key.symbol)

        painter.setPen(QPen(QColor(255, 255, 255, 127), 3))  # Black color, semi-transparent
        for i in range(1, len(self.visual_stroke)):
            painter.drawLine(self.visual_stroke[i - 1], self.visual_stroke[i]) 
                    
        resampled_trace = resample(self.visual_stroke, 25)  # Use visual_stroke instead of trace
        painter.setPen(QPen(QColor(0, 255, 0, 127), 3)) 
        for point in resampled_trace:
            painter.drawPoint(point)   

    def wordToStroke(self, word: str, d: int) -> list:
        stroke = []
        for char in word:
            # Find the key with the matching symbol
            key = next((k for k in self.keys if k.symbol == char), None)
            if key is not None:
                center = QPoint(int(key.x + key.width / 2), int(key.y + key.height / 2))  # Calculate center of key
                stroke.append(center)
        return resample(stroke, d)  # Resample stroke

    def sizeHint(self):
        max_x = max(key.x + key.width for key in self.keys)
        max_y = max(key.y + self.keyHeight for key in self.keys)
        return QSize(max_x + self.keySpacing, max_y + self.keySpacing)