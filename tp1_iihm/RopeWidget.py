import csv
from PyQt5.QtWidgets import QWidget
from PyQt5.QtGui import QPainter
from Target import Target
from PyQt5.QtCore import Qt
import random
import time
from RopeCursor import RopeCursor
from BubbleCursor import BubbleCursor
from PyQt5.QtCore import pyqtSignal


class RopeWidget(QWidget):
    closed = pyqtSignal()

    def __init__(self, all_targets_csv_name, selection_target_csv_name, username, bloc, parent=None):
        super().__init__(parent)
        self.username = username
        self.bloc = bloc
        self.all_targets = []
        self.all_target_size = 0
        self.selection_targets = []
        self.all_targets_csv_name = all_targets_csv_name
        selection_target_csv_name = selection_target_csv_name
        self.setMouseTracking(True)
        self.error_clicks = 0

        with open(all_targets_csv_name, 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                x, y, size = map(int, row[:3])
                target = Target(x, y, size)
                self.all_targets.append(target)
                self.all_target_size +=1

        with open(selection_target_csv_name, 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                x, y, size = map(float, row)
                target = Target(x, y, size)
                self.selection_targets.append(target)
                self.size = size
        
        self.cursor = RopeCursor(self.all_targets)
        self.select_next_target()

    def select_next_target(self):
        if self.cursor.closest and self.cursor.closest.to_select:
            self.cursor.closest.to_select = False

        if self.selection_targets:
            next_target = self.selection_targets.pop(0)
            for target in self.all_targets:
                if target.x == next_target.x and target.y == next_target.y and target.size == next_target.size:
                    target.to_select = True
            self.selection_start_time = time.time()
        else:
            self.closed.emit()
            self.close()

    def select_random_target(self):
        if self.cursor.closest and self.cursor.closest.to_select:
            self.cursor.closest.to_select = False
        random_target = random.choice(self.all_targets)
        random_target.to_select = True
        self.selection_start_time = time.time()

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            if self.cursor.closest and self.cursor.closest.to_select:
                selection_time = time.time() - self.selection_start_time
                print(f"Temps de sélection : {selection_time * 1000} ms")
                self.select_next_target()
                self.update()

                with open('results/results.csv', 'a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([self.username, "Rope", self.all_target_size, int(round(self.size)), self.bloc,15, selection_time, self.error_clicks])  # Replace 15 with the actual target value

                self.error_clicks = 0  
            else:
                self.error_clicks += 1  

    def paintEvent(self, event):
        painter = QPainter(self)
        self.cursor.paint(painter)
        for target in self.all_targets:
            target.paint(painter)
        
        
    
    def mouseMoveEvent(self, event):
        self.cursor.move(event.x(), event.y())
        self.update()
        

    