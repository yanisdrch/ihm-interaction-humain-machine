from PyQt5.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QComboBox, QPushButton

class ExpSetup(QDialog):
    def __init__(self, parent=None):
        super(ExpSetup, self).__init__(parent)
        self.setWindowTitle("Expérience")
        self.resize(400, 200)

        self.layout = QVBoxLayout()
    
        self.user_number_label = QLabel("User Number")
        self.user_number_input = QLineEdit()

        #self.technique_label = QLabel("Technique")
        #self.technique_input = QComboBox()
        #self.technique_input.addItems(["Bubble", "Rope", "Classic"])

        #self.density_label = QLabel("Density")
        #self.density_input = QComboBox()
        #self.density_input.addItems(["30", "60", "90"])

        #self.target_size_label = QLabel("Target Size")
        #self.target_size_input = QComboBox()
        #self.target_size_input.addItems(["6", "12", "18"])

        #self.repetitions_label = QLabel("Number of Repetitions")
        #self.repetitions_input = QLineEdit()

        self.submit_button = QPushButton("Submit")
        self.submit_button.clicked.connect(self.submit)

        self.layout.addWidget(self.user_number_label)
        self.layout.addWidget(self.user_number_input)
        #self.layout.addWidget(self.technique_label)
        #self.layout.addWidget(self.technique_input)
        #self.layout.addWidget(self.density_label)
        #self.layout.addWidget(self.density_input)
        #self.layout.addWidget(self.target_size_label)
        #self.layout.addWidget(self.target_size_input)
        #self.layout.addWidget(self.repetitions_label)
        #self.layout.addWidget(self.repetitions_input)
        self.layout.addWidget(self.submit_button)

        self.setLayout(self.layout)

    def submit(self):
        pass