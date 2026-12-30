
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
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


class ClubGroupsHomeScreen(QWidget):

    # Sends the entered session name to the workflow
    session_submitted = Signal(str)

    def __init__(self):
        super().__init__()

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

        self.heading = QLabel("Let's sort campers into clubs!")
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
        # SESSION NAME PROMPT
        # ------------------------------------------

        self.prompt = QLabel(
            "What would you like to call this week's camp session?"
        )
        self.prompt.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.prompt.setStyleSheet("""
            font-size: 20px;
            color: #263D2B;
        """)

        layout.addSpacing(15)
        layout.addWidget(self.prompt)

        # ------------------------------------------
        # SESSION NAME INPUT
        # ------------------------------------------

        self.session_input = QLineEdit()
        self.session_input.setPlaceholderText(
            "e.g. 2026 Junior High 1"
        )
        self.session_input.setFixedSize(380, 55)
        self.session_input.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.session_input.setStyleSheet("""
            QLineEdit {
                background-color: white;
                border: 2px solid #D5DED3;
                border-radius: 12px;
                padding: 10px 16px;
                font-size: 18px;
                color: #263D2B;
            }

            QLineEdit:focus {
                border: 2px solid #0A401B;
            }
        """)

        layout.addWidget(
            self.session_input,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        # ------------------------------------------
        # CONTINUE BUTTON
        # ------------------------------------------

        self.continue_button = QPushButton("Continue →")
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
                background-color: #AAB5AA;
                color: white;
            }
        """)

        layout.addSpacing(15)
        layout.addWidget(
            self.continue_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout.addStretch()

        self.setLayout(layout)

        # ------------------------------------------
        # ANIMATIONS
        # ------------------------------------------

        # Prompt and input fade in together
        self.prompt_effect = QGraphicsOpacityEffect(self.prompt)
        self.prompt.setGraphicsEffect(self.prompt_effect)
        self.prompt_effect.setOpacity(0)

        self.input_effect = QGraphicsOpacityEffect(self.session_input)
        self.session_input.setGraphicsEffect(self.input_effect)
        self.input_effect.setOpacity(0)

        self.button_effect = QGraphicsOpacityEffect(self.continue_button)
        self.continue_button.setGraphicsEffect(self.button_effect)
        self.button_effect.setOpacity(0)

        self.heading_effect = QGraphicsOpacityEffect(self.heading)
        self.heading.setGraphicsEffect(self.heading_effect)
        self.heading_effect.setOpacity(1)

        # Enable Continue when text is entered
        self.session_input.textChanged.connect(
            self.update_continue_button
        )

        self.continue_button.clicked.connect(
            self.submit_session
        )

        self.session_input.returnPressed.connect(
            self.submit_session
        )

    # ----------------------------------------------
    # START ANIMATIONS WHEN SCREEN APPEARS
    # ----------------------------------------------

    def showEvent(self, event):
        super().showEvent(event)

        if not self.animation_started:
            self.animation_started = True
            QTimer.singleShot(100, self.start_animations)

    # ----------------------------------------------
    # ANIMATION SEQUENCE
    # ----------------------------------------------

    def start_animations(self):

        # Heading slides down into view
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

        # Prompt fades in after heading
        QTimer.singleShot(650, self.fade_in_prompt)


    def fade_in_prompt(self):

        self.prompt_animation = QPropertyAnimation(
            self.prompt_effect, b"opacity"
        )
        self.prompt_animation.setDuration(900)
        self.prompt_animation.setStartValue(0)
        self.prompt_animation.setEndValue(1)
        self.prompt_animation.setEasingCurve(
            QEasingCurve.Type.InOutCubic
        )
        self.prompt_animation.start()

        # Input fades in slightly afterward
        self.input_animation = QPropertyAnimation(
            self.input_effect, b"opacity"
        )
        self.input_animation.setDuration(900)
        self.input_animation.setStartValue(0)
        self.input_animation.setEndValue(1)

        QTimer.singleShot(250, self.input_animation.start)

        # Continue button fades in
        self.button_animation = QPropertyAnimation(
            self.button_effect, b"opacity"
        )
        self.button_animation.setDuration(700)
        self.button_animation.setStartValue(0)
        self.button_animation.setEndValue(1)

        QTimer.singleShot(550, self.button_animation.start)

    # ----------------------------------------------
    # BUTTON FUNCTIONALITY
    # ----------------------------------------------

    def update_continue_button(self, text):

        self.continue_button.setEnabled(
            bool(text.strip())
        )

    def submit_session(self):

        session_name = self.session_input.text().strip()

        if not session_name:
            return

        self.continue_button.setEnabled(False)

        # Widgets and their corresponding opacity effects
        widgets = [
            (self.heading, self.heading_effect),
            (self.prompt, self.prompt_effect),
            (self.session_input, self.input_effect),
            (self.continue_button, self.button_effect)
        ]

        self.fade_out_animations = []

        # Track how many animations have finished
        self.animations_finished = 0

        for widget, effect in widgets:
            animation = QPropertyAnimation(effect, b"opacity")
            animation.setDuration(450)
            animation.setStartValue(effect.opacity())
            animation.setEndValue(0)
            animation.setEasingCurve(
                QEasingCurve.Type.InOutCubic
            )

            animation.finished.connect(
                lambda: self.fade_out_finished(session_name)
            )

            self.fade_out_animations.append(animation)

        for animation in self.fade_out_animations:
            animation.start()

    def fade_out_finished(self, session_name):

        self.animations_finished += 1

        if self.animations_finished == 4:
            self.session_submitted.emit(session_name)

    def reset(self):
        # Reset session input
        self.session_input.clear()

        # Disable Continue until new text is entered
        self.continue_button.setEnabled(False)

        # Reset heading position
        self.heading.setMaximumHeight(0)

        # Reset opacity
        self.heading_effect.setOpacity(1)
        self.prompt_effect.setOpacity(0)
        self.input_effect.setOpacity(0)
        self.button_effect.setOpacity(0)

        # Allow entrance animations to run again
        self.animation_started = False