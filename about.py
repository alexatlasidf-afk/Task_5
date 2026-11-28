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
                background-color: #f7f8fa;
            }
            QLabel {
                color: #373b44;
                background: transparent;
            }
            QLabel:first {
                font-size: 18px;
                font-weight: bold;
            }
            QDialogButtonBox QPushButton {
                min-width: 72px;
                min-height: 28px;
                background-color: #ffffff;
                color: #373b44;
                border: 1px solid #b8bcc6;
                border-radius: 6px;
            }
            QDialogButtonBox QPushButton:hover {
                background-color: #eceef3;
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
