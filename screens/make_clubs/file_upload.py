
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QFileDialog,
    QMessageBox,
    QGraphicsOpacityEffect,
    QSizePolicy,
)

from PySide6.QtCore import (
    Qt,
    QPropertyAnimation,
    QEasingCurve,
    QTimer,
    Signal,
)


class FileUploadScreen(QWidget):

    files_submitted = Signal(dict)

    def __init__(self):
        super().__init__()

        self.animation_started = False

        # Store uploaded file paths
        self.uploaded_files = {
            "gokart": None,
            "lasertag": None,
        }

        # ------------------------------------------
        # MAIN LAYOUT
        # ------------------------------------------

        self.main_layout = QVBoxLayout()
        layout = self.main_layout

        layout.setContentsMargins(60, 50, 60, 50)
        layout.setSpacing(20)

        layout.addStretch()

        # ------------------------------------------
        # HEADING
        # ------------------------------------------

        self.heading = QLabel(
            "The following reports are required"
        )

        self.heading.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.heading.setStyleSheet("""
            font-family: "Gagalin";
            font-size: 42px;
            color: #0A401B;
        """)

        self.heading.setMaximumHeight(0)

        self.heading.setSizePolicy(
            QSizePolicy.Policy.Preferred,
            QSizePolicy.Policy.Fixed
        )

        layout.addWidget(self.heading)

        # Subtitle
        self.subtitle = QLabel(
            "Please upload both reports to continue."
        )

        self.subtitle.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.subtitle.setStyleSheet("""
            font-size: 16px;
            color: #526354;
        """)

        layout.addWidget(self.subtitle)

        # ------------------------------------------
        # UPLOAD CARDS CONTAINER
        # ------------------------------------------
        self.filename_labels = {}

        self.cards_container = QWidget()

        self.cards_layout = QVBoxLayout()
        self.cards_layout.setContentsMargins(0, 0, 0, 0)
        self.cards_layout.setSpacing(18)

        self.cards_container.setLayout(
            self.cards_layout
        )

        layout.addWidget(self.cards_container)

        # Create the two upload cards
        self.create_upload_card(
            "GoKart Club Data",
            "gokart",
            "Export the GoKart Club Data report from your camp management software."
        )

        self.create_upload_card(
            "Laser Tag Club Data",
            "lasertag",
            "Export the Laser Tag Club Data report from your camp management software."
        )

        # ------------------------------------------
        # CONTINUE BUTTON
        # ------------------------------------------

        self.continue_button = QPushButton(
            "Continue →"
        )

        self.continue_button.setFixedSize(180, 50)
        self.continue_button.setEnabled(False)

        self.continue_button.setStyleSheet("""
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

        layout.addSpacing(10)

        layout.addWidget(
            self.continue_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout.addStretch()

        self.setLayout(layout)

        self.continue_button.clicked.connect(
            self.submit_files
        )

        # ------------------------------------------
        # ANIMATIONS
        # ------------------------------------------

        self.heading_effect = QGraphicsOpacityEffect(
            self.heading
        )
        self.heading.setGraphicsEffect(
            self.heading_effect
        )
        self.heading_effect.setOpacity(1)

        self.cards_effect = QGraphicsOpacityEffect(
            self.cards_container
        )
        self.cards_container.setGraphicsEffect(
            self.cards_effect
        )
        self.cards_effect.setOpacity(0)

        self.button_effect = QGraphicsOpacityEffect(
            self.continue_button
        )
        self.continue_button.setGraphicsEffect(
            self.button_effect
        )
        self.button_effect.setOpacity(0)

        self.subtitle_effect = QGraphicsOpacityEffect(
            self.subtitle
        )
        self.subtitle.setGraphicsEffect(
            self.subtitle_effect
        )
        self.subtitle_effect.setOpacity(1)

    # ----------------------------------------------
    # CREATE UPLOAD CARD
    # ----------------------------------------------

    def create_upload_card(
        self,
        report_name,
        report_key,
        instructions
    ):

        card = QFrame()
        card.setObjectName("uploadCard")

        card.setStyleSheet("""
            QFrame#uploadCard {
                background-color: white;
                border-radius: 14px;
            }
        """)

        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(22, 18, 22, 18)
        card_layout.setSpacing(15)

        card.setLayout(card_layout)

        # ------------------------------------------
        # CARD HEADER
        # ------------------------------------------

        header_layout = QHBoxLayout()

        name_label = QLabel(report_name)

        name_label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                border: none;
                font-size: 21px;
                font-weight: bold;
                color: #0A401B;
            }
        """)

        header_layout.addWidget(name_label)

        header_layout.addStretch()

        # Question mark button
        help_button = QPushButton("?")
        help_button.setFixedSize(28, 28)
        help_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        help_button.setStyleSheet("""
            QPushButton {
                background-color: #E8F0F8;
                color: #3976A8;
                border: none;
                border-radius: 14px;
                font-size: 17px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #D2E3F3;
                color: #205B8C;
            }
        """)

        # Hover tooltip and click popup
        help_button.setToolTip(instructions)

        help_button.clicked.connect(
            lambda checked=False, title=report_name, info=instructions:
                QMessageBox.information(
                    self,
                    title,
                    info
                )
        )

        header_layout.addWidget(help_button)

        card_layout.addLayout(header_layout)

        # ------------------------------------------
        # UPLOAD AREA
        # ------------------------------------------

        upload_layout = QHBoxLayout()
        upload_layout.setSpacing(15)

        # Filename label
        filename_label = QLabel("No file selected")
        self.filename_labels[report_key] = filename_label

        filename_label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                border: none;
                font-size: 15px;
                color: #899489;
            }
        """)

        upload_layout.addWidget(filename_label, 1)

        # Upload button
        upload_button = QPushButton("Choose File")
        upload_button.setFixedSize(140, 42)

        upload_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        upload_button.setStyleSheet("""
            QPushButton {
                background-color: #0A401B;
                color: white;
                font-size: 15px;
                border-radius: 9px;
            }

            QPushButton:hover {
                background-color: #426B4C;
            }
        """)

        upload_button.clicked.connect(
            lambda checked=False, key=report_key, label=filename_label:
                self.select_file(key, label)
        )

        upload_layout.addWidget(upload_button)

        card_layout.addLayout(upload_layout)

        self.cards_layout.addWidget(card)

    # ----------------------------------------------
    # SELECT FILE
    # ----------------------------------------------

    def select_file(self, report_key, filename_label):

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Report",
            "",
            "Spreadsheet Files (*.csv *.xlsx *.xls);;All Files (*)"
        )

        if not file_path:
            return

        # Save the full path
        self.uploaded_files[report_key] = file_path

        # Display just the filename
        import os

        filename = os.path.basename(file_path)

        filename_label.setText(
            f"✓  {filename}"
        )

        filename_label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                border: none;
                font-size: 15px;
                font-weight: bold;
                color: #0A401B;
            }
        """)
        self.check_uploads()

    # ----------------------------------------------
    # CHECK UPLOADS
    # ----------------------------------------------

    def check_uploads(self):

        all_uploaded = all(
            path is not None
            for path in self.uploaded_files.values()
        )

        self.continue_button.setEnabled(
            all_uploaded
        )

    # ----------------------------------------------
    # SUBMIT FILES
    # ----------------------------------------------

    def submit_files(self):

        if not all(self.uploaded_files.values()):
            return

        self.continue_button.setEnabled(False)

        # Save uploaded files so we can emit them after fading out
        self.files_to_submit = self.uploaded_files.copy()

        self.fade_out_animations = []
        self.animations_finished = 0

        # Fade out all screen elements
        effects = [
            self.heading_effect,
            self.subtitle_effect,
            self.cards_effect,
            self.button_effect
        ]

        for effect in effects:
            animation = QPropertyAnimation(
                effect, b"opacity"
            )

            animation.setDuration(500)
            animation.setStartValue(effect.opacity())
            animation.setEndValue(0)

            animation.setEasingCurve(
                QEasingCurve.Type.InOutCubic
            )

            animation.finished.connect(
                self.fade_out_finished
            )

            self.fade_out_animations.append(animation)

        for animation in self.fade_out_animations:
            animation.start()

    def fade_out_finished(self):

        self.animations_finished += 1

        # Wait until all four animations finish
        if self.animations_finished == 4:
            self.files_submitted.emit(
                self.files_to_submit
            )

    # ----------------------------------------------
    # START ANIMATIONS
    # ----------------------------------------------

    def showEvent(self, event):

        super().showEvent(event)

        if not self.animation_started:
            self.animation_started = True

            QTimer.singleShot(
                100,
                self.start_animations
            )

    def start_animations(self):

        # Animate heading
        self.heading_animation = QPropertyAnimation(
            self.heading,
            b"maximumHeight"
        )

        self.heading_animation.setDuration(900)
        self.heading_animation.setStartValue(0)
        self.heading_animation.setEndValue(
            self.heading.sizeHint().height()
        )

        self.heading_animation.setEasingCurve(
            QEasingCurve.Type.OutBack
        )

        self.heading_animation.start()

        QTimer.singleShot(
            500,
            self.fade_in_cards
        )

    def fade_in_cards(self):

        # Fade in upload cards
        self.cards_animation = QPropertyAnimation(
            self.cards_effect,
            b"opacity"
        )

        self.cards_animation.setDuration(800)
        self.cards_animation.setStartValue(0)
        self.cards_animation.setEndValue(1)

        self.cards_animation.setEasingCurve(
            QEasingCurve.Type.InOutCubic
        )

        self.cards_animation.start()

        # Fade in Continue button
        self.button_animation = QPropertyAnimation(
            self.button_effect,
            b"opacity"
        )

        self.button_animation.setDuration(700)
        self.button_animation.setStartValue(0)
        self.button_animation.setEndValue(1)

        self.button_animation.setEasingCurve(
            QEasingCurve.Type.InOutCubic
        )

        QTimer.singleShot(
            300,
            self.button_animation.start
        )

    def reset(self):
        # Clear uploaded file paths
        self.uploaded_files = {
            "gokart": None,
            "lasertag": None,
        }

        # Clear displayed filenames
        for label in self.filename_labels.values():
            label.setText("No file selected")
            label.setStyleSheet("""
                QLabel {
                    background-color: transparent;
                    border: none;
                    font-size: 15px;
                    color: #899489;
                }
            """)

        # Disable Continue
        self.continue_button.setEnabled(False)

        # Reset heading position
        self.heading.setMaximumHeight(0)

        # Restore opacity
        self.heading_effect.setOpacity(1)
        self.subtitle_effect.setOpacity(1)
        self.cards_effect.setOpacity(0)
        self.button_effect.setOpacity(0)

        # Reset animation state
        self.animation_started = False