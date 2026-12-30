# Ellieanna Parker 8/5/2026



# Ellieanna Parker 8/5/2026

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QStackedWidget,
)
from PySide6.QtGui import QFontDatabase

from app_paths import ASSETS
from screens.home import HomeScreen
from screens.make_clubs.workflow import ClubGroupsWorkflow


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Intent")

        # Load fonts
        font_id = QFontDatabase.addApplicationFont(
            str(ASSETS / "Gagalin-Regular.ttf")
        )

        if font_id == -1:
            print("Warning: Could not load Gagalin font.")

        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Main screen manager
        self.stack = QStackedWidget()

        # Create screens
        self.home_screen = HomeScreen(self.navigate)
        self.club_groups_screen = ClubGroupsWorkflow(self.navigate)

        # Register screens
        self.stack.addWidget(self.home_screen)
        self.stack.addWidget(self.club_groups_screen)

        # Starting screen
        self.stack.setCurrentWidget(self.home_screen)

        main_layout.addWidget(self.stack)
        self.setLayout(main_layout)

        # Application styling
        self.setStyleSheet("""
            QWidget {
                background-color: #F2F4EF;
                color: #263D2B;
            }
        """)

    # Main application navigation
    def navigate(self, screen):

        screens = {
            "home": self.home_screen,
            "club_groups": self.club_groups_screen,
        }

        if screen in screens:
            self.stack.setCurrentWidget(screens[screen])

            if screen == "club_groups":
                self.club_groups_screen.start_over()


# Application entry point
if __name__ == "__main__":

    app = QApplication([])

    window = MainWindow()
    window.showMaximized()

    app.exec()
