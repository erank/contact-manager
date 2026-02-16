from PySide6.QtWidgets import (QApplication, QMainWindow, QPushButton, 
                               QLabel, QLineEdit, QVBoxLayout, QWidget)
import sys

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My Python App")
        self.setGeometry(100, 100, 400, 250)
        
        # Create widgets
        self.label = QLabel("Enter your name:")
        self.text_input = QLineEdit()
        self.text_input.setPlaceholderText("Type here...")
        
        self.greet_button = QPushButton("Greet Me")
        self.greet_button.clicked.connect(self.on_greet_click)
        
        self.clear_button = QPushButton("Clear")
        self.clear_button.clicked.connect(self.on_clear_click)

        self.count_button = QPushButton("Count")
        self.count_button.clicked.connect(self.on_count_click)
        
        self.click_count = 0
        self.result_label = QLabel("")
        self.count_label = QLabel("")
        self.set_count_label(self.click_count)
        
        
        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.text_input)
        layout.addWidget(self.greet_button)
        layout.addWidget(self.count_button)
        layout.addWidget(self.clear_button)
        layout.addWidget(self.result_label)
        layout.addWidget(self.count_label)
        
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)
    
    def on_greet_click(self):
        name = self.text_input.text()
        if name:
            self.result_label.setText(f"Hello, {name}! Welcome to Python GUI development!")
        else:
            self.result_label.setText("Please enter your name first!")
    
    def on_clear_click(self):
        self.text_input.clear()
        self.result_label.setText("")

    def on_count_click(self):
        self.click_count += 1
        self.set_count_label(self.click_count)

    def set_count_label(self, click_count):
        self.count_label.setText(f"Click count is {click_count}.")


app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())