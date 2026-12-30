
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QFileDialog,
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtCore import (
    Qt,
    Signal,
    QTimer,
    QPropertyAnimation,
    QEasingCurve,
)
from PySide6.QtWidgets import QGraphicsOpacityEffect


class SuccessScreen(QWidget):

    save_location_selected = Signal(str)

    def __init__(self):
        super().__init__()

        self.save_folder = None

        self.animation_started = False

        # ------------------------------------------
        # MAIN LAYOUT
        # ------------------------------------------

        layout = QVBoxLayout()
        layout.setContentsMargins(60, 50, 60, 50)
        layout.setSpacing(20)

        layout.addStretch()

        # ------------------------------------------
        # HEADING
        # ------------------------------------------

        self.title = QLabel("Your reports are ready!")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.title.setStyleSheet("""
            font-family: "Gagalin";
            font-size: 42px;
            color: #0A401B;
        """)

        layout.addWidget(self.title)

        # ------------------------------------------
        # SUBTITLE
        # ------------------------------------------

        self.subtitle = QLabel(
            "Choose where you'd like to save your reports."
        )

        self.subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.subtitle.setStyleSheet("""
            font-size: 17px;
            color: #526354;
        """)

        layout.addWidget(self.subtitle)

        layout.addSpacing(20)

        # ------------------------------------------
        # CHOOSE FOLDER BUTTON
        # ------------------------------------------

        self.folder_button = QPushButton(
            "Choose Save Location"
        )

        self.folder_button.setFixedSize(240, 50)

        self.folder_button.setStyleSheet("""
            QPushButton {
                background-color: #0A401B;
                color: white;
                font-size: 16px;
                border-radius: 10px;
            }

            QPushButton:hover {
                background-color: #426B4C;
            }
        """)

        self.folder_button.clicked.connect(
            self.choose_folder
        )

        layout.addWidget(
            self.folder_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        # ------------------------------------------
        # SELECTED FOLDER LABEL
        # ------------------------------------------

        self.folder_label = QLabel(
            "No folder selected"
        )

        self.folder_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.folder_label.setWordWrap(True)

        self.folder_label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                color: #899489;
                font-size: 14px;
            }
        """)

        layout.addWidget(self.folder_label)

        # ------------------------------------------
        # SAVE BUTTON
        # ------------------------------------------

        self.save_button = QPushButton(
            "Save Reports →"
        )

        self.save_button.setFixedSize(200, 50)
        self.save_button.setEnabled(False)

        self.save_button.setStyleSheet("""
            QPushButton {
                background-color: #0A401B;
                color: white;
                font-size: 17px;
                border-radius: 10px;
            }

            QPushButton:hover {
                background-color: #426B4C;
            }

            QPushButton:disabled {
                background-color: #A8B9A5;
                color: #E8EBE5;
            }
        """)

        self.save_button.clicked.connect(
            self.save_reports
        )

        layout.addWidget(
            self.save_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout.addStretch()

        # ------------------------------------------
        # ANIMATION SETUP
        # ------------------------------------------

        # Heading slides in
        self.heading_effect = QGraphicsOpacityEffect(self.title)
        self.title.setGraphicsEffect(self.heading_effect)
        self.heading_effect.setOpacity(1)

        # Other elements fade in
        self.subtitle_effect = QGraphicsOpacityEffect(self.subtitle)
        self.subtitle.setGraphicsEffect(self.subtitle_effect)
        self.subtitle_effect.setOpacity(0)

        self.folder_button_effect = QGraphicsOpacityEffect(self.folder_button)
        self.folder_button.setGraphicsEffect(self.folder_button_effect)
        self.folder_button_effect.setOpacity(0)

        self.folder_label_effect = QGraphicsOpacityEffect(self.folder_label)
        self.folder_label.setGraphicsEffect(self.folder_label_effect)
        self.folder_label_effect.setOpacity(0)

        self.save_button_effect = QGraphicsOpacityEffect(self.save_button)
        self.save_button.setGraphicsEffect(self.save_button_effect)
        self.save_button_effect.setOpacity(0)

        # Hide heading initially
        self.title.setMaximumHeight(0)

        self.setLayout(layout)

    # ----------------------------------------------
    # CHOOSE FOLDER
    # ----------------------------------------------

    def choose_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Choose Where to Save Reports",
            ""
        )

        if not folder:
            return

        self.save_folder = folder

        self.folder_label.setText(
            f"✓  {folder}"
        )

        self.folder_label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                color: #0A401B;
                font-size: 14px;
                font-weight: bold;
            }
        """)

        self.save_button.setEnabled(True)

    # ----------------------------------------------
    # SAVE REPORTS
    # ----------------------------------------------

    def save_reports(self):

        if not self.save_folder:
            return

        self.save_button.setEnabled(False)

        self.save_location_selected.emit(
            self.save_folder
        )

    # ----------------------------------------------
    # ENTRANCE ANIMATIONS
    # ----------------------------------------------

    def showEvent(self, event):
        super().showEvent(event)

        if not self.animation_started:
            self.animation_started = True
            QTimer.singleShot(100, self.start_animations)

    def start_animations(self):

        # Slide heading down
        self.heading_animation = QPropertyAnimation(
            self.title, b"maximumHeight"
        )

        self.heading_animation.setDuration(650)
        self.heading_animation.setStartValue(0)
        self.heading_animation.setEndValue(
            self.title.sizeHint().height()
        )
        self.heading_animation.setEasingCurve(
            QEasingCurve.Type.OutCubic
        )

        self.heading_animation.finished.connect(
            self.fade_in_subtitle
        )

        self.heading_animation.start()

    def fade_in_subtitle(self):

        self.animate_opacity(
            self.subtitle_effect,
            0,
            1,
            400,
            self.fade_in_folder_button
        )

    def fade_in_folder_button(self):

        self.animate_opacity(
            self.folder_button_effect,
            0,
            1,
            400,
            self.fade_in_folder_label
        )

    def fade_in_folder_label(self):

        self.animate_opacity(
            self.folder_label_effect,
            0,
            1,
            350,
            self.fade_in_save_button
        )

    def fade_in_save_button(self):

        self.animate_opacity(
            self.save_button_effect,
            0,
            1,
            400
        )

    def animate_opacity(
            self,
            effect,
            start,
            end,
            duration,
            finished_callback=None
    ):

        animation = QPropertyAnimation(
            effect, b"opacity", self
        )

        animation.setDuration(duration)
        animation.setStartValue(start)
        animation.setEndValue(end)
        animation.setEasingCurve(
            QEasingCurve.Type.OutCubic
        )

        if finished_callback:
            animation.finished.connect(finished_callback)

        animation.start()

        # Keep reference so Python doesn't destroy it
        if not hasattr(self, "opacity_animations"):
            self.opacity_animations = []

        self.opacity_animations.append(animation)

    # ----------------------------------------------
    # RESET SCREEN
    # ----------------------------------------------

    def reset(self):

        self.save_folder = None

        self.folder_label.setText("No folder selected")
        self.folder_label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                color: #899489;
                font-size: 14px;
            }
        """)

        self.save_button.setEnabled(False)

        # Reset heading
        self.title.setMaximumHeight(0)

        # Reset opacity
        self.heading_effect.setOpacity(1)
        self.subtitle_effect.setOpacity(0)
        self.folder_button_effect.setOpacity(0)
        self.folder_label_effect.setOpacity(0)
        self.save_button_effect.setOpacity(0)

        # Allow animations to run again
        self.animation_started = False