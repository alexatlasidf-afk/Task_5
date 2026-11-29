from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QDialogButtonBox,
    QVBoxLayout,
)


class AboutDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("About")
        self.setGeometry(300, 300, 320, 170)
        self.setStyleSheet(
            """
            QDialog {
                background-color: #171a21;
                border: 1px solid #303640;
            }
            QLabel {
                color: #e7eaf0;
                background: transparent;
            }
            QLabel:first {
                font-size: 18px;
                font-weight: bold;
            }
            QDialogButtonBox QPushButton {
                min-width: 72px;
                min-height: 28px;
                background-color: #252b34;
                color: #e7eaf0;
                border: 1px solid #505866;
                border-radius: 6px;
            }
            QDialogButtonBox QPushButton:hover {
                background-color: #343b46;
            }
            """
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(25, 20, 25, 15)
        layout.setSpacing(12)

        title = QLabel("HeatTransfer")

        description = QLabel(
            "A visual heat-transfer model with two connected bodies."
        )
        description.setWordWrap(True)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok)
        buttons.accepted.connect(self.accept)

        layout.addWidget(title)
        layout.addWidget(description)
        layout.addWidget(buttons)


def show_about(parent=None):
    dialog = AboutDialog(parent)
    dialog.exec()
