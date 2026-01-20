import sys

from pymodbus.client import ModbusTcpClient
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication,
    QGraphicsScene,
    QGraphicsView,
    QLineEdit,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from Elementy.Graphic.AparatKierowniczyWidget import AparatKierowniczyWidget


class AparatGuiClient(QWidget):
    def __init__(self, host="127.0.0.1", port=5020, modbus_interface=None):
        """
        If `modbus_interface` (an instance of Symulacja.Modbus.ModbusInterface) is provided,
        the widget will use it directly (shared in-process) and call its `write_holding`.
        Otherwise it falls back to a pymodbus TCP client (legacy behavior).
        """
        super().__init__()

        self.setWindowTitle("Sterowanie aparatem kierowniczym")
        self.resize(600, 500)

        self.modbus_interface = modbus_interface

        self.setpoint = 0  # % otwarcia

        # ===== LAYOUT =====
        layout = QVBoxLayout(self)
        self.setLayout(layout)

        # ===== SCENA GRAFICZNA =====
        self.scene = QGraphicsScene()
        self.view = QGraphicsView(self.scene)

        layout.addWidget(self.view)

        # ===== APARAT KIEROWNICZY (rysunek) =====
        self.aparat_item = AparatKierowniczyWidget(
            center_x=0, center_y=0, HEIGHT=200, WIDTH=400
        )
        self.scene.addItem(self.aparat_item)

        # Ustawiamy obszar sceny i dopasowujemy widok
        self.scene.setSceneRect(self.aparat_item.boundingRect())

        # ===== KONTROLKI =====
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(0, 100)
        self.slider.setValue(0)
        layout.addWidget(self.slider)

        self.edit = QLineEdit("0")
        self.edit.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.edit)

        self.btn_apply = QPushButton("ZASTOSUJ")
        layout.addWidget(self.btn_apply)

        # ===== SYGNAŁY =====
        self.slider.valueChanged.connect(self.on_slider_changed)
        self.edit.editingFinished.connect(self.on_edit_changed)
        self.btn_apply.clicked.connect(self.send_control)

    # =========================
    # LOGIKA STEROWANIA
    # =========================
    def on_slider_changed(self, value):
        self.setpoint = value
        self.edit.setText(str(value))

    def on_edit_changed(self):
        try:
            value = float(self.edit.text())
        except ValueError:
            return

        value = max(0.0, min(100.0, value))
        self.setpoint = int(value)
        self.slider.setValue(self.setpoint)

    def send_control(self):
        if self.modbus_interface is not None:
            try:
                # ModbusInterface exposes `write_holding(name, value)`
                self.modbus_interface.write_holding("otwarcie_zaworu", self.setpoint)
                print(f"Wysłano nową nastawe: {self.setpoint}%")
            except Exception as e:
                print(f"Nie udało się wysłać przez shared ModbusInterface: {e}")
            return

        # Fallback to TCP client behavior (legacy)
        if self.client is None or not getattr(self.client, "connected", False):
            print("Brak połączenia z PLC")
            return

        # Holding Register 0 – otwarcie zaworu
        self.client.write_register(0, self.setpoint)
        print(f"Wysłano nastawę: {self.setpoint}%")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AparatGuiClient()
    window.show()
    sys.exit(app.exec_())
