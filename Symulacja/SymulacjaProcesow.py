from PyQt5.QtCore import QObject, QTimer, pyqtSignal

from Elementy.Proces.AparatKierowniczy import AparatKierowniczy
from Elementy.Proces.PradnicaSynchroniczna import PradnicaSynchroniczna
from Elementy.Proces.TurbinaWodna import TurbinaWodna
from Elementy.Proces.Zbiornik import Zbiornik
from Symulacja.Modbus import ModbusInterface


class ProcesEngine(QObject):
    tick = pyqtSignal()  # potrzebny do synchronizacji z GUI, poczytaj o tym

    def __init__(self, dt=0.1):
        super().__init__()

        self.dt = dt  # krok w sekundach

        # Deklaracja modeli

        self.turbina = TurbinaWodna(Tw=3.5, Kq=0.02)
        self.pradnica = PradnicaSynchroniczna(J=10.0, D=0.2)
        self.pradnica.set_load(1.5)
        self.aparat = AparatKierowniczy()
        self.zbiornik = Zbiornik(max_volume=10000)
        self.Man = 14.8  # Losowa satała w celu uproszczenia
        self.energia = 0
        # MODBUS (prace trwają)
        self.modbus = ModbusInterface()

        # Czasomierz
        self.timer = QTimer()
        self.timer.timeout.connect(self.loop)

    def loop(self):
        dt = self.dt

        otwarcie_zaworu = self.modbus.read_holding("otwarcie_zaworu")
        self.aparat.set_angle(otwarcie_zaworu)

        # sprawdzanie poziomu wody
        if self.zbiornik.current_volume <= 0:
            flow = 0
        else:
            flow = self.aparat.flow

        self.zbiornik.remove_water(flow * dt)

        moment = self.turbina.update(flow, dt)
        omega = self.pradnica.update(moment, dt)
        czestotliwosc = self.pradnica.frequency
        print(f"Omega: {omega}, Moment: {moment}, Częstotliwość: {czestotliwosc}")
        self.energia += omega * self.Man * dt
        # Pod testy
        """if omega == 0:
            self.freq = 0
        else:
            freq = self.pradnica.frequency"""

        self.modbus.write_input("objetosc", self.zbiornik.current_volume)
        self.modbus.write_input("omega", omega)
        self.modbus.write_input("czestotliwosc", czestotliwosc)
        self.modbus.write_input("moment", moment)
        self.modbus.write_input("energia", self.energia)

        self.tick.emit()
