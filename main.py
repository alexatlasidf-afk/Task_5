from PySide6.QtWidgets import (
    QApplication,
    QDoubleSpinBox,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
)


class HeatTransfer(QWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("HeatTransfer")
        self.setFixedSize(620, 360)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(40, 35, 40, 25)
        main_layout.setSpacing(20)

        blocks_layout = QHBoxLayout()
        blocks_layout.setSpacing(0)

        left_body = QLabel()
        right_body = QLabel()
        tube = QLabel()

        body_style = (
            "background-color: #c98f46;"
            "border: 2px solid #6d4c2a;"
            "border-radius: 8px;"
        )
        for body in (left_body, right_body):
            body.setFixedSize(170, 120)
            body.setStyleSheet(body_style)

        tube.setFixedSize(100, 18)
        tube.setStyleSheet("background-color: black;")

        blocks_layout.addWidget(left_body)
        blocks_layout.addWidget(tube)
        blocks_layout.addWidget(right_body)

        main_layout.addLayout(blocks_layout)

        properties_layout = QHBoxLayout()
        properties_layout.setSpacing(35)

        left_properties = self.create_properties()
        right_properties = self.create_properties()

        properties_layout.addLayout(left_properties)
        properties_layout.addLayout(right_properties)
        main_layout.addLayout(properties_layout)

    def create_properties(self):
        layout = QFormLayout()
        layout.setLabelAlignment(
            QLabel().alignment()
        )
        layout.setHorizontalSpacing(12)
        layout.setVerticalSpacing(8)

        for text in ("Temp.", "Mass", "Spec.Heat"):
            label = QLabel(text)
            label.setStyleSheet("color: black;")

            spinbox = QDoubleSpinBox()
            spinbox.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            spinbox.setRange(-1000000.0, 1000000.0)
            spinbox.setDecimals(3)
            spinbox.setFixedWidth(135)

            layout.addRow(label, spinbox)

        return layout


if __name__ == "__main__":
    app = QApplication([])
    window = HeatTransfer()
    window.show()
    app.exec()
