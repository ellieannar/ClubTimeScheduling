# Club time scheduling application
# Ellieanna Parker 8/5/2026

import sys

from PySide6.QtWidgets import QApplication

from gui import MainWindow


def main():
    app = QApplication(sys.argv)

    window = MainWindow()
    window.showFullScreen()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()