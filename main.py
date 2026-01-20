import sys

from PyQt5.QtWidgets import QApplication

from GUI.AKWindow.KontrolaAK import AparatGuiClient
from GUI.MainWindow import MainWindow
from Symulacja.Modbus import ModbusInterface
from Symulacja.SymulacjaProcesow import ProcesEngine

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Twozenie ModbusInterface
    modbus = ModbusInterface(host="127.0.0.1", port=5020)

    engine = ProcesEngine(dt=0.1)
    engine.modbus = modbus

    try:
        modbus.holding_changed.connect(
            lambda name, value: engine.aparat.set_angle(int(value))
            if name == "otwarcie_zaworu"
            else None
        )
    except Exception:
        pass

    # Twozenie UI
    main_window = MainWindow()
    main_window.modbus_interface = modbus
    main_window.engine = engine
    main_window.show()

    engine.timer.start(int(engine.dt * 1000))

    # Twozenie UI kontroli AK
    ak_window = AparatGuiClient(modbus_interface=modbus)
    ak_window.show()

    sys.exit(app.exec_())
