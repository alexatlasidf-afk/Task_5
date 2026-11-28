from PySide6.QtWidgets import (
    QApplication,
    QDoubleSpinBox,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QSlider,
    QVBoxLayout,
    QWidget,
    QPushButton,
)
from PySide6.QtCore import Qt
from pathlib import Path
from about import show_about

class HeatTransfer(QWidget):

    def __init__(self):
        super().__init__()
        self.setObjectName("heatTransfer")
        self.setWindowTitle("HeatTransfer")
        self.setGeometry(100, 100, 820, 520)

        qss_path = Path(__file__).with_name("style.qss")
        self.setStyleSheet(qss_path.read_text(encoding="utf-8"))

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(45, 35, 45, 25)
        main_layout.setSpacing(20)

        blocks_layout = QHBoxLayout()
        blocks_layout.setSpacing(0)
        blocks_layout.setContentsMargins(0, 0, 0, 0)
        blocks_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        left_body = QLabel()
        right_body = QLabel()
        tube = QLabel()
        left_slider = QSlider(Qt.Orientation.Vertical)
        right_slider = QSlider(Qt.Orientation.Vertical)

        left_body.setObjectName("leftBody")
        right_body.setObjectName("rightBody")
        tube.setObjectName("tube")
        left_slider.setObjectName("leftSlider")
        right_slider.setObjectName("rightSlider")

        blocks_layout.addWidget(left_slider)
        blocks_layout.addWidget(left_body)
        blocks_layout.addWidget(tube)
        blocks_layout.addWidget(right_body)
        blocks_layout.addWidget(right_slider)

        main_layout.addLayout(blocks_layout)

        properties_layout = QHBoxLayout()
        properties_layout.setSpacing(20)

        left_properties = self.create_properties()

        action_layout = QVBoxLayout()
        action_layout.setSpacing(10)
        action_layout.setContentsMargins(0, 0, 0, 0)

        start_button = QPushButton("Start")
        start_button.setObjectName("startButton")
        graphs_button = QPushButton("Graphs")
        graphs_button.setObjectName("graphsButton")

        action_layout.addStretch()
        action_layout.addWidget(start_button)
        action_layout.addWidget(graphs_button)
        action_layout.addStretch()

        right_properties = self.create_properties()

        properties_layout.addLayout(left_properties)
        properties_layout.addLayout(action_layout)
        properties_layout.addLayout(right_properties)
        main_layout.addLayout(properties_layout)

        footer_layout = QHBoxLayout()
        footer_layout.addStretch()
        about_button = QPushButton("About")
        about_button.setObjectName("aboutButton")
        about_button.clicked.connect(self.show_about)
        footer_layout.addWidget(about_button)
        main_layout.addLayout(footer_layout)

    def show_about(self):
        show_about(self)

    def create_properties(self):
        layout = QFormLayout()
        layout.setHorizontalSpacing(12)
        layout.setVerticalSpacing(8)

        for text in ("Temp.", "Mass", "Spec.Heat"):
            label = QLabel(text)

            spinbox = QDoubleSpinBox()
            spinbox.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            spinbox.setRange(0, 1000000)
            spinbox.setDecimals(3)
            if text == "Temp.":
                spinbox.setReadOnly(True)
                spinbox.setObjectName("temperatureSpinBox")
            layout.addRow(label, spinbox)

        return layout


if __name__ == "__main__":
    app = QApplication([])
    window = HeatTransfer()
    window.show()
    app.exec()
