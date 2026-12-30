
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
)
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

from app_paths import ASSETS


class HomeScreen(QWidget):

    def __init__(self, navigate):
        super().__init__()

        self.navigate = navigate

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(20)

        # Logo
        self.logo = QLabel()
        logo_path = ASSETS / "logo.jpg"

        pixmap = QPixmap(str(logo_path))
        self.logo.setPixmap(
            pixmap.scaled(
                118, 82,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
        )
        self.logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Title
        self.title = QLabel("Intent")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title.setStyleSheet("""
            font-size: 36px;
            font-weight: bold;
            font-family: "Gagalin";
        """)

        # Subtitle
        self.subtitle = QLabel(
            "Welcome! What would you like to do today?"
        )
        self.subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.subtitle.setStyleSheet("""
            font-size: 16px;
        """)

        # Buttons
        self.manage_button = QPushButton("Make Club Groups")
        self.reports_button = QPushButton("Something Else")

        for button in [self.manage_button, self.reports_button]:
            button.setFixedSize(250, 55)
            button.setStyleSheet("""
                QPushButton {
                    font-size: 18px;
                    border-radius: 8px;
                    background-color: #0A401B;
                    color: white;
                }

                QPushButton:hover {
                    background-color: #426B4C;
                }
            """)

        # Navigation
        self.manage_button.clicked.connect(
            lambda: self.navigate("club_groups")
        )

        # Button layout
        button_layout = QHBoxLayout()
        button_layout.setSpacing(20)
        button_layout.addWidget(self.manage_button)
        button_layout.addWidget(self.reports_button)

        # Assemble layout
        layout.addWidget(self.logo)
        layout.addWidget(self.title)
        layout.addWidget(self.subtitle)
        layout.addSpacing(20)
        layout.addLayout(button_layout)

        self.setLayout(layout)
