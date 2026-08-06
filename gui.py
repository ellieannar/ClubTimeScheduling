# Ellieanna Parker 8/5/2026

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QGroupBox,
)


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        # -------------------------
        # Window Settings
        # -------------------------
        self.setWindowTitle("Camp Club Scheduler")
        self.resize(700, 500)

        # -------------------------
        # Main Layout
        # -------------------------
        main_layout = QVBoxLayout()

        # =========================
        # Input Files Section
        # =========================
        input_group = QGroupBox("Input Files")
        input_layout = QVBoxLayout()

        input_layout.addWidget(QLabel("File selection will go here."))

        input_group.setLayout(input_layout)

        # =========================
        # Settings Section
        # =========================
        settings_group = QGroupBox("Settings")
        settings_layout = QVBoxLayout()

        settings_layout.addWidget(QLabel("Club settings will go here."))

        settings_group.setLayout(settings_layout)

        # =========================
        # Output Section
        # =========================
        output_group = QGroupBox("Output")
        output_layout = QVBoxLayout()

        output_layout.addWidget(QLabel("Output folder and options will go here."))

        output_group.setLayout(output_layout)

        # =========================
        # Generate Button
        # =========================
        generate_button = QPushButton("Generate Reports")

        # =========================
        # Assemble Window
        # =========================
        main_layout.addWidget(input_group)
        main_layout.addWidget(settings_group)
        main_layout.addWidget(output_group)
        main_layout.addStretch()      # Pushes the button to the bottom
        main_layout.addWidget(generate_button)

        self.setLayout(main_layout)