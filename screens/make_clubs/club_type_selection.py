
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QGraphicsOpacityEffect,
    QSizePolicy,
    QCheckBox,
)
from PySide6.QtCore import (
    Qt,
    QPropertyAnimation,
    QEasingCurve,
    QTimer,
    Signal,
)


class ClubSelectionScreen(QWidget):

    clubs_submitted = Signal(dict)

    def __init__(self):
        super().__init__()

        self.animation_started = False

        # ------------------------------------------
        # MAIN LAYOUT
        # ------------------------------------------

        self.main_layout = QVBoxLayout()
        layout = self.main_layout

        layout.setContentsMargins(60, 50, 60, 50)
        layout.setSpacing(25)

        layout.addStretch()

        # ------------------------------------------
        # HEADING
        # ------------------------------------------

        self.heading = QLabel(
            "This week, we can accommodate..."
        )
        self.heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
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

        # ------------------------------------------
        # CLUB OPTIONS CONTAINER
        # ------------------------------------------

        self.club_rows = []

        self.rows_container = QWidget()

        self.rows_layout = QVBoxLayout()
        self.rows_layout.setContentsMargins(0, 0, 0, 0)
        self.rows_layout.setSpacing(15)

        self.rows_container.setLayout(self.rows_layout)

        layout.addWidget(self.rows_container)

        self.gokart_capacity = self.create_club_row(
            "GoKart Club",
            20
        )

        self.lasertag_capacity = self.create_club_row(
            "LaserTag Club",
            20
        )

        # ------------------------------------------
        # CONTINUE BUTTON
        # ------------------------------------------

        self.continue_button = QPushButton("Continue →")
        self.continue_button.setFixedSize(180, 50)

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
        """)

        layout.addSpacing(15)

        layout.addWidget(
            self.continue_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout.addStretch()

        self.setLayout(self.main_layout)

        # ------------------------------------------
        # ANIMATIONS
        # ------------------------------------------

        self.heading_effect = QGraphicsOpacityEffect(
            self.heading
        )
        self.heading.setGraphicsEffect(self.heading_effect)
        self.heading_effect.setOpacity(1)

        self.rows_effect = QGraphicsOpacityEffect(
            self.rows_container
        )

        self.rows_container.setGraphicsEffect(
            self.rows_effect
        )

        self.rows_effect.setOpacity(0)

        self.button_effect = QGraphicsOpacityEffect(
            self.continue_button
        )
        self.continue_button.setGraphicsEffect(
            self.button_effect
        )
        self.button_effect.setOpacity(0)

        self.continue_button.clicked.connect(
            self.submit_clubs
        )

    # ----------------------------------------------
    # CREATE CLUB ROW
    # ----------------------------------------------

    def create_club_row(self, club_name, default_capacity):

        row = QWidget()

        row_layout = QHBoxLayout()
        row_layout.setContentsMargins(25, 20, 25, 20)
        row_layout.setSpacing(15)

        row.setLayout(row_layout)

        row.setStyleSheet("""
            QWidget {
                background-color: white;
                border-radius: 14px;
            }
        """)

        # Club name
        name_label = QLabel(club_name)
        name_label.setStyleSheet("""
            font-size: 21px;
            font-weight: bold;
            color: #0A401B;
        """)

        # Capacity prompt
        prompt_label = QLabel("Up to")
        prompt_label.setStyleSheet("""
            font-size: 16px;
            color: #263D2B;
        """)

        # Capacity input
        capacity_input = QLineEdit()
        capacity_input.setText(str(default_capacity))
        capacity_input.setFixedSize(75, 45)
        capacity_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        capacity_input.setMaxLength(3)

        from PySide6.QtGui import QIntValidator

        capacity_input.setValidator(
            QIntValidator(1, 999)
        )

        capacity_input.setStyleSheet("""
            QLineEdit {
                background-color: #F2F4EF;
                border: 2px solid #A8B9A5;
                border-radius: 10px;
                font-size: 18px;
                color: #0A401B;
                padding: 5px;
            }

            QLineEdit:focus {
                border: 2px solid #0A401B;
                background-color: white;
            }
        """)

        ending_label = QLabel("campers per club time")
        ending_label.setStyleSheet("""
            font-size: 16px;
            color: #263D2B;
        """)

        row_layout.addWidget(name_label)
        row_layout.addStretch()
        row_layout.addWidget(prompt_label)
        row_layout.addWidget(capacity_input)
        row_layout.addWidget(ending_label)

        # Add the completed row to the rows container
        self.rows_layout.addWidget(row)

        return capacity_input

    # ----------------------------------------------
    # UPDATE CLUB STYLES
    # ----------------------------------------------

    def update_club_styles(self):

        for checkbox, name_label, prompt_label, capacity_input, ending_label in self.club_rows:

            if checkbox.isChecked():

                # Enable number input
                capacity_input.setEnabled(True)

                # Restore normal text colors
                name_label.setStyleSheet("""
                    font-size: 21px;
                    font-weight: bold;
                    color: #0A401B;
                """)

                prompt_label.setStyleSheet("""
                    font-size: 16px;
                    color: #263D2B;
                """)

                ending_label.setStyleSheet("""
                    font-size: 16px;
                    color: #263D2B;
                """)

                capacity_input.setStyleSheet("""
                    QLineEdit {
                        background-color: #FFFFFF;
                        color: #263D2B;
                        border: 2px solid #A8B9A5;
                        border-radius: 10px;
                        padding: 8px;
                    }

                    QLineEdit:focus {
                        border: 2px solid #0A401B;
                    }
                """)

            else:

                # Disable number input
                capacity_input.setEnabled(False)

                # Fade text colors
                name_label.setStyleSheet("""
                    font-size: 21px;
                    font-weight: bold;
                    color: #A6AEA3;
                """)

                prompt_label.setStyleSheet("""
                    font-size: 16px;
                    color: #B8BFB5;
                """)

                ending_label.setStyleSheet("""
                    font-size: 16px;
                    color: #B8BFB5;
                """)

                capacity_input.setStyleSheet("""
                    QLineEdit {
                        background-color: #E8EBE5;
                        color: #A6AEA3;
                        border: 2px solid #E0E5DD;
                        border-radius: 10px;
                        padding: 8px;
                    }
                """)

    # ----------------------------------------------
    # START ANIMATIONS
    # ----------------------------------------------

    def showEvent(self, event):

        super().showEvent(event)

        if not self.animation_started:
            self.animation_started = True
            QTimer.singleShot(100, self.start_animations)

    def start_animations(self):

        self.heading_animation = QPropertyAnimation(
            self.heading, b"maximumHeight"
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

        QTimer.singleShot(500, self.fade_in_rows)

    def fade_in_rows(self):

        # Fade in both club rows together
        self.rows_animation = QPropertyAnimation(
            self.rows_effect, b"opacity"
        )

        self.rows_animation.setDuration(800)
        self.rows_animation.setStartValue(0)
        self.rows_animation.setEndValue(1)
        self.rows_animation.setEasingCurve(
            QEasingCurve.Type.InOutCubic
        )

        self.rows_animation.start()

        # Fade in Continue button afterward
        self.button_animation = QPropertyAnimation(
            self.button_effect, b"opacity"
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
    # ----------------------------------------------
    # SUBMIT CLUBS
    # ----------------------------------------------

    def submit_clubs(self):

        clubs = {}

        # Validate GoKart capacity
        gokart_capacity = self.gokart_capacity.text()

        if not gokart_capacity or int(gokart_capacity) < 1:
            self.gokart_capacity.setFocus()
            return

        clubs["gokart"] = int(gokart_capacity)

        # Validate LaserTag capacity
        lasertag_capacity = self.lasertag_capacity.text()

        if not lasertag_capacity or int(lasertag_capacity) < 1:
            self.lasertag_capacity.setFocus()
            return

        clubs["lasertag"] = int(lasertag_capacity)

        self.continue_button.setEnabled(False)

        self.fade_out_animations = []
        self.animations_finished = 0

        effects = [
            self.heading_effect,
            self.rows_effect,
            self.button_effect
        ]

        for effect in effects:
            animation = QPropertyAnimation(
                effect, b"opacity"
            )

            animation.setDuration(450)
            animation.setStartValue(effect.opacity())
            animation.setEndValue(0)

            animation.setEasingCurve(
                QEasingCurve.Type.InOutCubic
            )

            animation.finished.connect(
                lambda clubs=clubs: self.fade_out_finished(clubs)
            )

            self.fade_out_animations.append(animation)

        for animation in self.fade_out_animations:
            animation.start()

    def fade_out_finished(self, clubs):

        self.animations_finished += 1

        if self.animations_finished == 3:
            self.clubs_submitted.emit(clubs)

    def reset(self):

        # Reset capacities
        self.gokart_capacity.setText("20")
        self.lasertag_capacity.setText("20")

        # Re-enable Continue
        self.continue_button.setEnabled(True)

        # Restore heading position
        self.heading.setMaximumHeight(0)

        # Reset opacity
        self.heading_effect.setOpacity(1)
        self.rows_effect.setOpacity(0)
        self.button_effect.setOpacity(0)

        # Reset animations
        self.animation_started = False
