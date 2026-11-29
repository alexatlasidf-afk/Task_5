from PySide6.QtWidgets import (
    QApplication,
    QDoubleSpinBox,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QSlider,
    QVBoxLayout,
    QWidget,
    QPushButton,
    QMessageBox,
)
from PySide6.QtCore import Qt , QTimer
from pathlib import Path
from About import AboutWindow
#from about import show_about
from body import Body
from graphs import show_graphs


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

        conductivity_layout = QVBoxLayout()
        conductivity_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        conductivity_layout.setSpacing(6)

        conductivity_label = QLabel("Conductivity")
        conductivity_label.setObjectName("conductivityLabel")
        conductivity_field = QWidget()
        conductivity_field.setObjectName("conductivityField")
        conductivity_field_layout = QHBoxLayout(conductivity_field)
        conductivity_field_layout.setContentsMargins(8, 0, 8, 0)
        conductivity_field_layout.setSpacing(6)
        self.conductivity_input = QDoubleSpinBox()
        self.conductivity_input.setObjectName("conductivityInput")
        self.conductivity_input.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        self.conductivity_input.setRange(0.01, 10)
        self.conductivity_input.setDecimals(2)
        self.conductivity_input.setValue(1.0)

        conductivity_unit = QLabel("J/s°C")
        conductivity_unit.setObjectName("conductivityUnit")
        conductivity_field_layout.addWidget(self.conductivity_input, 1)
        conductivity_field_layout.addWidget(conductivity_unit)

        conductivity_layout.addWidget(conductivity_label)
        conductivity_layout.addWidget(conductivity_field)
        main_layout.addLayout(conductivity_layout)

        self.left_body = QLabel()
        self.right_body = QLabel()
        self.tube = QLabel()
        self.left_slider = QSlider(Qt.Orientation.Vertical)
        self.right_slider = QSlider(Qt.Orientation.Vertical)

        self.left_body.setObjectName("leftBody")
        self.right_body.setObjectName("rightBody")
        self.tube.setObjectName("tube")
        self.left_slider.setObjectName("leftSlider")
        self.right_slider.setObjectName("rightSlider")

        self.left_slider.setRange(0,2000)
        self.right_slider.setRange(0,2000)
        self.left_slider.setSingleStep(1)
        self.right_slider.setSingleStep(1)

        blocks_layout.addWidget(self.left_slider)
        blocks_layout.addWidget(self.left_body)
        blocks_layout.addWidget(self.tube)
        blocks_layout.addWidget(self.right_body)
        blocks_layout.addWidget(self.right_slider)

        main_layout.addLayout(blocks_layout)

        properties_layout = QHBoxLayout()
        properties_layout.setSpacing(20)

        left_properties = self.create_properties(1)

        action_layout = QVBoxLayout()
        action_layout.setSpacing(10)
        action_layout.setContentsMargins(0, 0, 0, 0)
        action_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.start_button = QPushButton("Start")
        self.start_button.setObjectName("startButton")
        self.start_button.setCheckable(True)
        self.start_button.toggled.connect(self.start_stop_button)

        graphs_button = QPushButton("Graphs")
        graphs_button.setObjectName("graphsButton")
        graphs_button.clicked.connect(self.show_graphs)

        action_layout.addStretch()
        action_layout.addWidget(self.start_button, alignment=Qt.AlignmentFlag.AlignCenter)
        action_layout.addWidget(graphs_button, alignment=Qt.AlignmentFlag.AlignCenter)
        action_layout.addStretch()

        right_properties = self.create_properties(2)

        properties_layout.addLayout(left_properties)
        properties_layout.addLayout(action_layout)
        properties_layout.addLayout(right_properties)
        main_layout.addLayout(properties_layout)

        footer_layout = QHBoxLayout()
        footer_layout.addStretch()
        about_button = QPushButton("About")
        about_button.setObjectName("aboutButton")
        self.about_window = AboutWindow()
        about_button.clicked.connect(self.about_window_show)
        footer_layout.addWidget(about_button)
        main_layout.addLayout(footer_layout)

        self.left_slider.setValue(2000)
        self.right_slider.setValue(0)
        self.left_slider.valueChanged.connect(self.left_temperature_changed)
        self.right_slider.valueChanged.connect(self.right_temperature_changed)
        self.left_temperature_changed()
        self.right_temperature_changed()

        self.body1_temp_history = []
        self.body2_temp_history = []
        self.body1 = None
        self.body2 = None
        self.small_delta_temps = 1.0
        self.experiment_time = 0.0
        self.timer = QTimer(self)
        self.timer.setInterval(100)
        self.dt = self.timer.interval()/1000
        self.time_history = []
        self.timer.timeout.connect(self.timer_func)

    def about_window_show(self):
        self.about_window.show()

    def show_graphs(self):
        show_graphs(self)

    def create_properties(self,body_id: float=0.0):
        layout = QFormLayout()
        layout.setHorizontalSpacing(12)
        layout.setVerticalSpacing(8)

        if not hasattr(self, "body_inputs"):
            self.body_inputs = {}
        self.body_inputs[body_id] = {}

        fields = [
        ("temp", "Temp.", " °C", True, 1, 200.0, 0.0),
        ("mass", "Mass", " kg", False, 2, 10.0, 0.01),
        ("h_cap", "H. Cap.", " J/kg°C", False, 2, 0.4, 0.01),
        ]

        for key, text, suffix, is_read_only, decimals, default_val, minimum in fields:
            label = QLabel(text)
            label.setStyleSheet("font-size: 15px; font-weight: bold;")

            spinbox = QDoubleSpinBox()
            spinbox.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            spinbox.setRange(minimum,1000)
            spinbox.setDecimals(decimals)
            spinbox.setSuffix(suffix)
            spinbox.setReadOnly(is_read_only)
            spinbox.setValue(default_val)
            spinbox.setObjectName(f"body_{body_id}_{key}_spinbox")

            spinbox.setMinimumHeight(30)
            if is_read_only:
                spinbox.setStyleSheet("background-color: #e6e6e6; border: 1px solid #505866; border-radius: 5px;")
                spinbox.lineEdit().setStyleSheet("color: #111111; background-color: #e6e6e6;")
            else:
                spinbox.setStyleSheet("background-color: #2b303b; border: 1px solid #4a5260; border-radius: 5px;")
                spinbox.lineEdit().setStyleSheet("color: #ffffff; background-color: #2b303b;")

            self.body_inputs[body_id][key] = spinbox
            layout.addRow(label, spinbox)

        return layout

    def left_temperature_changed(self):
        temp = self.left_slider.value() /10
        self.body_inputs[1]["temp"].setValue(temp)
        red_value = int((temp/200)*255)
        self.left_body.setStyleSheet(f"background-color: rgb({red_value},0,0);")

    def right_temperature_changed(self):
        temp = self.right_slider.value() /10
        self.body_inputs[2]["temp"].setValue(temp)
        red_value = int((temp/200)*255)
        self.right_body.setStyleSheet(f"background-color: rgb({red_value},0,0);")
             
    def start_stop_button(self, is_running: bool):
        if is_running:
            left = self.body_inputs[1]
            right = self.body_inputs[2]

            self.body1 = Body(left["mass"].value(), left["h_cap"].value(), left["temp"].value())
            self.body2 = Body(right["mass"].value(), right["h_cap"].value(), right["temp"].value())

            self.experiment_time = 0.0
            self.time_history =[0.0]
            self.body1_temp_history = [self.body1.temperature]
            self.body2_temp_history = [self.body2.temperature]

            self.set_inputs_enabled(False)
            self.start_button.setText("Stop")
            self.timer.start()

        else:
            self.timer.stop()
            self.start_button.setText("Start")
            self.set_inputs_enabled(True)

    def set_inputs_enabled(self, enabled: bool):
        self.left_slider.setEnabled(enabled)
        self.right_slider.setEnabled(enabled)
        for body in (1, 2):
            self.body_inputs[body]["mass"].setReadOnly(not enabled)   
            self.body_inputs[body]["h_cap"].setReadOnly(not enabled)
        self.conductivity_input.setReadOnly(not enabled)
            
    def timer_func(self):
        self.conductivity = float(self.conductivity_input.value())
        i_1 = self.conductivity * (self.body2.temperature - self.body1.temperature)
        i_2 = self.conductivity * (self.body1.temperature - self.body2.temperature)
        dheat_1 = i_1 * self.dt
        dheat_2 = i_2 * self.dt

        temp_1 = self.body1.add_heat(dheat_1)
        temp_2 = self.body2.add_heat(dheat_2)

        self.experiment_time += self.dt
        self.body1_temp_history.append(temp_1)
        self.body2_temp_history.append(temp_2)
        self.time_history.append(self.experiment_time)

        self.left_slider.setValue(round(temp_1*10))
        self.right_slider.setValue(round(temp_2*10))

        if abs(temp_1-temp_2) < self.small_delta_temps:
            self.start_button.setChecked(False)
            QMessageBox.information(self, "Equilibrium reached", "You have reached equilibrium!")


        
if __name__ == "__main__":
    app = QApplication([])
    window = HeatTransfer()
    window.show()
    app.exec()