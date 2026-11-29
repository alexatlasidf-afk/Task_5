from PySide6.QtWidgets import QComboBox, QPushButton,QDialog,QLabel,QHBoxLayout,QMessageBox,QVBoxLayout

import matplotlib.pyplot as plt
import numpy as np

class GraphWindow(QDialog):
     
    def __init__(self, parent=None):
        super().__init__(parent)
        self.main_window = parent
        self.setWindowTitle("Graphs Window")
        self.setGeometry(300, 300, 420, 80)

        layout = QHBoxLayout(self)

        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2"])

        draw_button = QPushButton("Draw")
        clear_button = QPushButton("Clear")
        export_button = QPushButton("Export to Excel")

        draw_button.clicked.connect(self.draw_graph)
        clear_button.clicked.connect(self.clear_graph)
        export_button.clicked.connect(self.export_to_excel)

        layout.addWidget(self.body_combo)
        layout.addWidget(draw_button)
        layout.addWidget(clear_button)
        layout.addWidget(export_button)


    def draw_graph(self):
        pass

    def clear_graph(self):
        pass

    def export_to_excel(self):
        pass


def show_graphs(parent=None):
    dialog = GraphWindow(parent)
    dialog.show() 