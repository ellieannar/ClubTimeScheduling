
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PySide6.QtCore import QTimer

class LoadingScreen(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        title = QLabel("Loading")
        title.setStyleSheet("font-size: 32px; font-weight: bold;")

        layout.addWidget(title)
        self.setLayout(layout)
