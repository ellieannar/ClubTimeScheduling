# Ellieanna Parker 8/5/2026
from fileinput import filename
from pathlib import Path

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QGroupBox,
    QFileDialog,
    QHBoxLayout,
    QSpinBox,
    QCheckBox,
    QLineEdit
)

from scheduler import read_club_file, CLUB_TYPE, settings, sort_campers


class MainWindow(QWidget):

    # Action for when they add a file
    def select_file(self, club_type: CLUB_TYPE):
        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Select a File",
            "",
        )

        if not filename:
            return

        if club_type == CLUB_TYPE.GO_KART:
            self.gokart_label.setText(Path(filename).name)

        elif club_type == CLUB_TYPE.LASER_TAG:
            self.lasertag_label.setText(Path(filename).name)

        read_club_file(club_type, filename)

    def generate_reports(self):
        print("Generate reports clicked")
        settings.leadership_lists = self.leadership_checkbox.isChecked()
        settings.counselor_lists = self.counselor_checkbox.isChecked()
        settings.store_lists = self.store_checkbox.isChecked()
        settings.gokart_capacity = self.gokart_capacity.value()
        settings.lasertag_capacity = self.lasertag_capacity.value()

        # logic
        sort_campers(self)

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Camp Club Scheduler")
        self.resize(700, 500)

        main_layout = QVBoxLayout()

        # =========================
        # Input Files Section
        # =========================
        input_group = QGroupBox("Upload Files")
        input_layout = QVBoxLayout()

        input_layout.addWidget(QLabel("Select the club .csv files"))

        # Go Kart Club File Upload
        gokart_row = QHBoxLayout()

        gokart_row.addWidget(QLabel("Go Kart Club"))

        self.gokart_button = QPushButton("Browse...")
        self.gokart_button.clicked.connect(
            lambda: self.select_file(CLUB_TYPE.GO_KART)
        )

        gokart_row.addWidget(self.gokart_button)

        self.gokart_label = QLabel("No file selected")
        gokart_row.addWidget(self.gokart_label)

        input_layout.addLayout(gokart_row)

        # Laser Tag Club File Upload
        lasertag_row = QHBoxLayout()

        lasertag_row.addWidget(QLabel("Laser Tag Club"))

        self.lasertag_button = QPushButton("Browse...")
        self.lasertag_button.clicked.connect(
            lambda: self.select_file(CLUB_TYPE.LASER_TAG)
        )

        lasertag_row.addWidget(self.lasertag_button)

        self.lasertag_label = QLabel("No file selected")
        lasertag_row.addWidget(self.lasertag_label)

        input_layout.addLayout(lasertag_row)
        input_group.setLayout(input_layout)

        # =========================
        # Settings Section
        # =========================
        settings_group = QGroupBox("Settings")
        settings_layout = QVBoxLayout()

        settings_layout.addWidget(QLabel("Club settings will go here."))

        # GoKart Capacity
        self.gokart_capacity = QSpinBox()
        self.gokart_capacity.setRange(1, 50)
        self.gokart_capacity.setValue(20)

        settings_layout.addWidget(QLabel("Go Kart Capacity"))
        settings_layout.addWidget(self.gokart_capacity)

        # Lasertag Capacity
        self.lasertag_capacity = QSpinBox()
        self.lasertag_capacity.setRange(1, 50)
        self.lasertag_capacity.setValue(20)

        settings_layout.addWidget(QLabel("Laser Tag Capacity"))
        settings_layout.addWidget(self.lasertag_capacity)

        # Clubs
        self.clubtime_inputs = []

        for i, default_text in enumerate(settings.club_times, start=1):
            row = QHBoxLayout()

            row.addWidget(QLabel(f"Club {i} Label"))

            input_box = QLineEdit(default_text)
            row.addWidget(input_box)

            settings_layout.addLayout(row)

            self.clubtime_inputs.append(input_box)


        settings_group.setLayout(settings_layout)

        # =========================
        # Output Section
        # =========================
        output_group = QGroupBox("Output")
        output_layout = QVBoxLayout()

        output_layout.addWidget(QLabel("Output folder and options will go here."))

        self.leadership_list_row = QHBoxLayout()
        self.counselor_list_row = QHBoxLayout()
        self.store_list_row = QHBoxLayout()

        self.leadership_checkbox = QCheckBox("Leadership & Club Leader List")
        self.leadership_checkbox.setChecked(True)

        self.leadership_list_row.addWidget(self.leadership_checkbox)

        self.counselor_checkbox = QCheckBox("Counselor Lists")
        self.counselor_checkbox.setChecked(True)

        self.counselor_list_row.addWidget(self.counselor_checkbox)

        self.store_checkbox = QCheckBox("Store and Snak Shak Lists")
        self.store_checkbox.setChecked(True)

        self.store_list_row.addWidget(self.store_checkbox)

        output_layout.addLayout(self.leadership_list_row)
        output_layout.addLayout(self.counselor_list_row)
        output_layout.addLayout(self.store_list_row)

        output_group.setLayout(output_layout)

        # =========================
        # Generate Button
        # =========================
        generate_button = QPushButton("Generate Reports")
        generate_button.clicked.connect(self.generate_reports)

        # =========================
        # Assemble Window
        # =========================
        main_layout.addWidget(input_group)
        main_layout.addWidget(settings_group)
        main_layout.addWidget(output_group)
        main_layout.addStretch()  # Pushes the button to the bottom
        main_layout.addWidget(generate_button)

        self.setLayout(main_layout)
