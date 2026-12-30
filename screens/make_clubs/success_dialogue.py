
from PySide6.QtWidgets import (
    QDialog, QLabel, QPushButton, QVBoxLayout, QWidget
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class SuccessDialog(QDialog):
    def __init__(self, report_count, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Reports Saved")
        self.setFixedSize(420, 340)
        self.setModal(True)

        self.setStyleSheet("""
            QDialog {
                background-color: #F2F4EF;
                border-radius: 20px;
            }

            QLabel {
                color: #263D2B;
            }

            QPushButton {
                background-color: #0A401B;
                color: white;
                border: none;
                border-radius: 12px;
                padding: 13px;
                font-size: 15px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #426B4C;
            }
        """)

        layout = QVBoxLayout()
        layout.setContentsMargins(35, 30, 35, 30)
        layout.setSpacing(15)

        # Success icon
        icon = QLabel("✓")
        icon.setAlignment(Qt.AlignCenter)
        icon.setFixedSize(65, 65)
        icon.setStyleSheet("""
            background-color: #DCE9DC;
            color: #0A401B;
            border-radius: 32px;
            font-size: 38px;
            font-weight: bold;
        """)

        # Center the icon
        icon_container = QVBoxLayout()
        icon_container.addWidget(icon, alignment=Qt.AlignCenter)

        # Heading
        title = QLabel("Reports Saved!")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Gagalin", 25))

        # Description
        message = QLabel(
            f"Your {report_count} reports have been successfully saved."
        )
        message.setAlignment(Qt.AlignCenter)
        message.setWordWrap(True)
        message.setStyleSheet("font-size: 14px; color: #526454;")

        # Home button
        home_button = QPushButton("Back to Home")
        home_button.setCursor(Qt.PointingHandCursor)
        home_button.clicked.connect(self.accept)

        layout.addLayout(icon_container)
        layout.addWidget(title)
        layout.addWidget(message)
        layout.addStretch()
        layout.addWidget(home_button)

        self.setLayout(layout)
