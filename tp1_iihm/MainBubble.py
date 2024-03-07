from PyQt5.QtWidgets import QApplication, QMainWindow
import sys
from RopeWidget import RopeWidget
from NormalWidget import NormalWidget
from ExpSetup import ExpSetup
from BubbleWidget import BubbleWidget
import time
from PyQt5.QtWidgets import QMessageBox



class MainBubble(QMainWindow):
    def __init__(self, parent=None):
        super(MainBubble, self).__init__(parent)
        self.resize(1024, 800)

        self.exp_setup = ExpSetup()
        self.exp_setup.submit_button.clicked.connect(self.start_game)
        self.exp_setup.show()

        self.techniques = ['Rope', 'Bubble', 'Normal']
        self.file_indices = list(range(9))  
        self.current_technique_index = 0
        self.current_file_index = 0
        self.bloc = 1

        self.username = ""

    def start_game(self):
        self.username = self.exp_setup.user_number_input.text()
        
        self.exp_setup.close()

        n = len(self.techniques)
        latin_square_techniques = self.latin_square(n)

        user_index = int(self.username) 
        self.techniques = [self.techniques[i-1] for i in latin_square_techniques[user_index % n]]

        self.start_next_game()

    def start_next_game(self):
        if self.current_file_index >= len(self.file_indices):
            self.current_file_index = 0
            self.current_technique_index += 1

            self.change_technique()

        if self.current_technique_index >= len(self.techniques):
            self.current_technique_index = 0 
            self.bloc += 1 

        if self.bloc >= 3:
            print("All games completed")
            return

        technique = self.techniques[self.current_technique_index]
        index = self.file_indices[self.current_file_index]

        targets_file = f"random_generate/{technique}/targets_{index}.csv"
        to_select_targets_file = f"random_generate/{technique}/to_select_targets_{index}.csv"
        
        if technique == 'Rope':
            self.bubble_widget = RopeWidget(targets_file, to_select_targets_file, self.username, self.bloc)
        elif technique == 'Bubble':
            self.bubble_widget = BubbleWidget(targets_file, to_select_targets_file, self.username, self.bloc)
        elif technique == 'Normal':
            self.bubble_widget = NormalWidget(targets_file, to_select_targets_file, self.username, self.bloc)
        
        self.bubble_widget.closed.connect(self.start_next_game)
        self.setCentralWidget(self.bubble_widget)
        self.show()

        self.current_file_index += 1
    
    def change_technique(self):
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Information)
        msg.setText("Pause")
        msg.setInformativeText("Changement de pointeur, cliquez sur OK pour continuer.")
        msg.setWindowTitle("Pause")
        msg.setStandardButtons(QMessageBox.Ok)
        retval = msg.exec_()

    def latin_square(self, n):
        square = [[0]*n for _ in range(n)]
        square[0] = list(range(1, n+1))
        for i in range(1, n):
            square[i] = square[i-1][1:] + [square[i-1][0]]
        return square

def main():
    app = QApplication(sys.argv)
    main_window = MainBubble()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()