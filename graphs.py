from PySide6.QtWidgets import QComboBox, QPushButton,QDialog,QLabel,QHBoxLayout,QMessageBox,QVBoxLayout

import matplotlib.pyplot as plt
import numpy as np

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg

import os
import csv
from pathlib import Path

from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton,
    QMessageBox,
)
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg   # הופך גרף של matplotlib ל-widget של Qt


class GraphWindow(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.main_window = parent
        self.setWindowTitle("Graphs")
        self.setGeometry(300, 200, 700, 500)

        self.setStyleSheet(
            """
            QDialog {
                background-color: #171a21;
            }
            QComboBox {
                min-height: 30px;
                padding: 2px 8px;
                background-color: #2b303b;
                color: #f1f3f6;
                border: 1px solid #4a5260;
                border-radius: 5px;
            }
            QComboBox QAbstractItemView {
                background-color: #2b303b;
                color: #f1f3f6;
                selection-background-color: #de5223;
            }
            QPushButton {
                min-height: 30px;
                background-color: #de5223;
                color: #f0f2f5;
                border: 1px solid #ffffff;
                border-radius: 7px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #343b46;
                border-color: #788294;
            }
            QPushButton:pressed {
                background-color: #1d222a;
            }
            """
        )

        main_layout = QVBoxLayout(self)

        plt.style.use("dark_background")
        self.figure, self.axes = plt.subplots(layout="constrained")
        self.figure.set_facecolor("#171a21")
        self.canvas = FigureCanvasQTAgg(self.figure)
        main_layout.addWidget(self.canvas)

        buttons_layout = QHBoxLayout()

        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2", "Both"])

        draw_button = QPushButton("Draw")
        clear_button = QPushButton("Clear")
        export_button = QPushButton("Export")

        draw_button.clicked.connect(self.draw_graph)
        clear_button.clicked.connect(self.clear_graph)
        export_button.clicked.connect(self.export_to_excel)

        buttons_layout.addWidget(self.body_combo)
        buttons_layout.addWidget(draw_button)
        buttons_layout.addWidget(clear_button)
        buttons_layout.addWidget(export_button)
        main_layout.addLayout(buttons_layout)

        self.set_axes_labels()

    def set_axes_labels(self):
        self.axes.set_facecolor("#1f232b")
        self.axes.set_xlabel("Time [s]", fontweight="bold")
        self.axes.set_ylabel("Temperature [°C]", fontweight="bold")
        self.axes.grid(True, linestyle="--", alpha=0.3)

    def draw_graph(self):
        if len(self.main_window.time_history) ==0:
            QMessageBox.warning(self, "No data", "Run the simulation first!")

            return

        time = self.main_window.time_history
        choice = self.body_combo.currentText()
        existing = self.axes.get_legend_handles_labels()[1]

        if (choice == "Body 1" or choice == "Both") and "Body 1" not in existing:
            self.axes.plot(time, self.main_window.body1_temp_history,color ="#36ff39", linewidth = 2 , label = "Body 1")
        if (choice == "Body 2" or choice == "Both") and "Body 2" not in existing:
            self.axes.plot(time, self.main_window.body2_temp_history,color = "#4a9eff", linewidth = 2, label = "Body 2")

        self.axes.legend()
        self.canvas.draw()

    def clear_graph(self):

        self.axes.clear()
        self.set_axes_labels()
        self.canvas.draw()

    def export_to_excel(self):
        if len(self.main_window.time_history) ==0:
            QMessageBox.warning(self, "No data", "Run the simulation first.")
            return

        file_path = Path(__file__).with_name("simulation_data.csv")

        with open(file_path,"w",newline= "") as file:
            writer = csv.writer(file)
            writer.writerow(["Time [sec]","Temperature 1 [Celsius]", "Temperature 2 [Celsius]"])

            for i in range(len(self.main_window.time_history)):
                writer.writerow([
                    round(self.main_window.time_history[i], 2),
                    round(self.main_window.body1_temp_history[i], 2),
                    round(self.main_window.body2_temp_history[i], 2),
                ])

        os.system(f'start excel "{file_path}" ')

def show_graphs(parent=None):
    dialog = GraphWindow(parent)
    dialog.show()