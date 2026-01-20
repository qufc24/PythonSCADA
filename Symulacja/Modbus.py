import asyncio
import threading

from pymodbus.datastore import (
    ModbusDeviceContext,
    ModbusSequentialDataBlock,
    ModbusServerContext,
)
from pymodbus.server import StartAsyncTcpServer
from PyQt5.QtCore import QObject, pyqtSignal


class ObservableDataBlock(ModbusSequentialDataBlock):
    """Podklasa ModbusSequentialDataBlock, która wywołuje funkcję zwrotną (callback) w momencie ustawiania wartości.
    Sygnatura tej funkcji to (address, values), co odpowiada parametrom metody setValues. Przy pomocy chata"""

    def __init__(self, address, values, set_callback=None):
        super().__init__(address, values)
        self._set_callback = set_callback

    def setValues(self, address, values):
        # First perform the normal set
        super().setValues(address, values)
        # Then notify callback (if any)
        if self._set_callback:
            try:
                self._set_callback(address, values)
            except Exception as e:
                # Don't let callback failures break the Modbus server
                print(f"ObservableDataBlock callback error: {e}")


class ModbusInterface(QObject):
    holding_changed = pyqtSignal(str, int)

    def __init__(self, host="localhost", port=5020):
        super().__init__()
        self.context = self.create_datastore()

        # Mapa rejestrów
        self.input = {
            "otwarcie_zaworu": 0,
        }

        self.output = {
            "objetosc": 0,
            "omega": 1,
            "czestotliwosc": 2,
            "moment": 3,
            "energia": 4,
        }

        # Start serwera, jak poniższa nazwa mówi
        self.start_server(host, port)

    def create_datastore(self):
        # Modbus kontekst
        in_block = ObservableDataBlock(0, [0] * 10, set_callback=self._hr_set_callback)
        out_block = ModbusSequentialDataBlock(0, [0] * 10)
        device = ModbusDeviceContext(hr=in_block, ir=out_block)
        return ModbusServerContext(devices=device, single=True)

    def write_holding(self, name, value):
        # Zmiana wartości oraz emitowanie sygnału

        if name == "otwarcie_zaworu":
            value = max(0.0, min(100.0, value))

        adres = self.input[name]
        # Aktualizacja datastore
        self.context[0].setValues(3, adres, [int(value)])

        # Emitowanie QT sygnału (try/expect dla obsługi wyjątków)
        try:
            self.holding_changed.emit(name, int(value))
        except Exception:
            pass

    def _hr_set_callback(self, address, values):
        try:
            for i, val in enumerate(values):
                ad = address + i
                for name, mapped_addr in self.input.items():
                    if mapped_addr == ad:
                        try:
                            self.holding_changed.emit(name, int(val))
                        except Exception:
                            pass
        except Exception as e:
            print(f"Blad wstecznego wyszukiwania hr error: {e}")

    def read_holding(self, name):
        adres = self.input[name]
        return self.context[0].getValues(3, adres, 1)[0]

    def write_input(self, name, value):
        adres = self.output[name]
        self.context[0].setValues(4, adres, [int(value)])

    def read_input(self, name):
        adres = self.output[name]
        return self.context[0].getValues(4, adres, 1)[0]

    def start_server(self, host, port):
        def run():
            asyncio.run(
                StartAsyncTcpServer(
                    context=self.context,
                    address=(host, port),
                )
            )

        thread = threading.Thread(target=run, daemon=True)
        thread.start()
