from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton
import sys
    
class MainWindow(QMainWindow):
       def __init__(self):
           super().__init__()
           self.setWindowTitle("My App")
           button = QPushButton("Click Me")
           button.clicked.connect(self.on_click)
           self.setCentralWidget(button)
       
       def on_click(self):
           print("Button clicked!")

app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())