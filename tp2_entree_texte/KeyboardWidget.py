import json
from PyQt5.QtWidgets import QWidget
from PyQt5.QtGui import QPainter, QPen, QFont
from PyQt5.QtCore import Qt, QSize
from Key import Key
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtGui import QColor
from PyQt5.QtGui import QCursor
from PyQt5.QtCore import QPoint
from Dictionnaire import Dictionnaire
import time
from Reconnaisseur import *
from PyQt5.QtCore import QRect

class KeyboardWidget(QWidget):

    newLetter = pyqtSignal(str)
    newWord = pyqtSignal(str)  # New signal for word selection


    def __init__(self):
        super().__init__()

        self.distance = 70

        self.setMouseTracking(True)
        self.loadLayout()
        self.trace = []
        self.last_stroke = []
        self.mouse_pressed = False
        self.visual_stroke = []
        self.dictionnaire = Dictionnaire('mots.txt', self, self.distance)
        self.match_finders = [] 
        #self.sample_rate = 20
        #self.sample_rate_it = 0
        self.starting_letter = None
        newLetter = pyqtSignal(str)
        newWord = pyqtSignal(str)
        self.reco = []
        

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
        self.visual_stroke = [event.pos()] 
        self.press_time = time.time() 

        for key in self.keys:
            if key.isOver(event.pos()):
                self.starting_letter = key.symbol
                break
            else:
                self.starting_letter = None
        
        # Check if a recommended word was clicked
        if len(self.reco) > 0:
            word_width = self.width() // len(self.reco)
            for i, word in enumerate(self.reco):
                word_rect = QRect(i * word_width, 0, word_width, 20)
                if word_rect.contains(event.pos()):
                    self.newWord.emit(word)  # Emit newWord signal
                    self.reco = []  # Clear the recommendations
                    break

                
    def mouseMoveEvent(self, event):
        if self.mouse_pressed:
            # Add all points to last_stroke without resampling
            self.last_stroke.append(event.pos())
            self.visual_stroke.append(event.pos())
            self.update()
        
    def mouseReleaseEvent(self, event):
        self.mouse_pressed = False
        release_time = time.time() 

        if release_time - self.press_time < 0.2:  
            for key in self.keys:
                if key.isOver(event.pos()):
                    self.newLetter.emit(key.symbol)

        else:
            self.last_stroke = resample(self.last_stroke, self.distance)
            print("Stroke finished:", self.last_stroke)
            print("Nombre de points dans la dernière stroke:", len(self.last_stroke))
            if self.starting_letter is not None:
                best_matches = find_best_match(self.last_stroke, self.dictionnaire, self.starting_letter)
                self.reco = best_matches
                for match in best_matches:
                    print("Best match:", match)
            

        self.visual_stroke = []
        self.update()
    
    def handleMatchFinderFinished(self):
        sender = self.sender()
        self.match_finders.remove(sender)

    def handleMatchFound(self, best_match):
        print("Best match:", best_match)

    def paintEvent(self, event):
        with QPainter(self) as painter:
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

            painter.setPen(QPen(QColor(0, 0, 0, 127), 3)) 
            for i in range(1, len(self.visual_stroke)):
                painter.drawLine(self.visual_stroke[i - 1], self.visual_stroke[i]) 

            resampled_trace = resample(self.visual_stroke, 25)  
            for point in resampled_trace:
                painter.drawPoint(point) 
                
            # Draw word recommendations
            painter.setFont(QFont('Arial', 12))
            painter.setPen(QPen(Qt.black, 1))
            if len(self.reco) > 0:  # Check if self.reco is not empty
                word_width = self.width() // len(self.reco)
                for i, word in enumerate(self.reco):
                    painter.drawText(i * word_width, 20, word)  # Draw words at the top of the keyboard
    def wordToStroke(self, word: str, d: int) -> list:
        stroke = []
        for char in word:
            key = next((k for k in self.keys if k.symbol == char), None)
            if key is not None:
                center = QPoint(int(key.x + key.width / 2), int(key.y + key.height / 2))  
                stroke.append(center)
        return resample(stroke, d)

    def sizeHint(self):
        max_x = max(key.x + key.width for key in self.keys)
        max_y = max(key.y + self.keyHeight for key in self.keys)
        return QSize(max_x + self.keySpacing, max_y + self.keySpacing)