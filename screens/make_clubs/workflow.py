import shutil
from pathlib import Path

from PySide6.QtWidgets import QWidget, QVBoxLayout, QStackedWidget, QHBoxLayout, QPushButton, QMessageBox

from scheduler import read_club_file, CLUB_TYPE, sort_campers
from .club_groups_home import ClubGroupsHomeScreen
from .club_type_selection import ClubSelectionScreen
from .file_upload import FileUploadScreen
from .loading import LoadingScreen
from .success import SuccessScreen
from PySide6.QtWidgets import QGraphicsOpacityEffect
from PySide6.QtCore import QPropertyAnimation, QEasingCurve, QTimer, Qt
from screens.make_clubs.success_dialogue import SuccessDialog


class ClubGroupsData:

    def __init__(self):
        self.sessions = []
        self.clubs = []
        self.schedule = {}
        self.files = {}
        self.generated_groups = None


class ClubGroupsWorkflow(QWidget):

    def __init__(self, navigate):
        super().__init__()

        self.navigate = navigate

        # Shared data for all five screens
        self.data = ClubGroupsData()

        # Screen manager
        self.stack = QStackedWidget()

        # Create screens
        self.club_groups_home = ClubGroupsHomeScreen()
        self.club_selection = ClubSelectionScreen()
        self.club_schedule = ClubSelectionScreen()
        self.file_upload = FileUploadScreen()
        self.loading = LoadingScreen()
        self.success = SuccessScreen()

        # Register screens
        self.screens = {
            "club_groups_home.py": self.club_groups_home,
            "club_selection": self.club_selection,
            "club_schedule": self.club_schedule,
            "file_upload": self.file_upload,
            "loading": self.loading,
            "success": self.success,
        }

        for screen in self.screens.values():
            self.stack.addWidget(screen)

        # Main layout
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 25, 30, 25)

        # Back to home button
        self.home_button = QPushButton("⌂  Home")

        self.home_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.home_button.setFixedSize(115, 42)

        self.home_button.setStyleSheet("""
            QPushButton {
                background-color: #E1EADF;
                color: #0A401B;
                border: 1px solid #C8D6C5;
                border-radius: 12px;
                font-size: 14px;
                font-weight: bold;
                padding: 6px 12px;
            }

            QPushButton:hover {
                background-color: #D1E0D0;
                border: 1px solid #A8BDA7;
            }

            QPushButton:pressed {
                background-color: #C2D4C1;
            }
        """)

        self.home_button.clicked.connect(
            lambda: self.navigate("home")
        )

        # Top navigation
        top_layout = QHBoxLayout()
        top_layout.addWidget(self.home_button)
        top_layout.addStretch()

        self.club_groups_home.session_submitted.connect(
            self.start_club_selection
        )

        self.club_selection.clubs_submitted.connect(
            self.start_file_uploading
        )

        self.file_upload.files_submitted.connect(
            self.start_loading
        )

        self.success.save_location_selected.connect(
            self.save_reports
        )

        layout.addLayout(top_layout)
        layout.addWidget(self.stack)

        self.setLayout(layout)

        # Starting screen
        self.show_screen("club_groups_home.py")

    def show_screen(self, screen):

        if screen in self.screens:
            self.stack.setCurrentWidget(self.screens[screen])

    def start_club_selection(self, session_name):

        self.data.session_name = session_name

        self.show_screen("club_selection")


    def start_file_uploading(self):
        self.show_screen("file_upload")

    def start_loading(self, files):

        self.data.files = files

        self.show_screen("loading")

        # Give the loading screen time to appear
        QTimer.singleShot(100, self.process_files)

    def process_files(self):

        read_club_file(
            CLUB_TYPE.GO_KART,
            self.data.files["gokart"]
        )

        read_club_file(
            CLUB_TYPE.LASER_TAG,
            self.data.files["lasertag"]
        )

        self.generate_reports()

    def generate_reports(self):

        sort_campers(self)

        self.show_screen("success")

    def save_reports(self, folder):

        try:
            # Create the destination folder
            folder_name = f"{self.data.session_name} - Clubs"
            destination_folder = Path(folder) / folder_name

            destination_folder.mkdir(parents=True, exist_ok=True)

            # Copy all generated reports into the new folder
            for report in self.generated_reports:
                destination = destination_folder / report.name
                shutil.copy2(report, destination)

            # Show success dialog
            dialog = SuccessDialog(
                report_count=len(self.generated_reports),
                parent=self
            )

            dialog.exec()

            self.navigate("home")

        except Exception as e:
            QMessageBox.critical(
                self,
                "Error Saving Reports",
                f"Something went wrong while saving the reports:\n{e}"
            )

    def start_over(self):
        # Reset generated reports
        self.generated_reports = []

        # Reset shared workflow data
        self.data.files = {}
        self.data.session_name = ""
        self.data.sessions = []
        self.data.clubs = []
        self.data.schedule = {}
        self.data.generated_groups = None

        # Reset all screens
        self.club_groups_home.reset()
        self.club_selection.reset()
        self.file_upload.reset()
        self.success.reset()

        # Return to first screen
        self.show_screen("club_groups_home.py")