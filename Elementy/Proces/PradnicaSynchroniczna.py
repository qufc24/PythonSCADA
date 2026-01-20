from Elementy.element import Integrator, Proces


class PradnicaSynchroniczna(Proces):
    def __init__(self, J=8.0, D=0.1):
        super().__init__()
        self.integrator = Integrator()
        self.omega = 0.0
        self.J = J
        self.D = D
        self.load_torque = 0.0  # Moment obrotowy obciążenia (po ang. ponieważ krócej)

    def set_load(self, torque):
        self.load_torque = torque

    def update(self, moment_turbiny, dt):
        domega = (moment_turbiny - self.load_torque - self.D * self.omega) / self.J

        self.omega = self.integrator.update(domega, dt)
        return self.omega

    @property
    def frequency(self):
        return (
            self.omega / (2 * 3.14)
        )  # testy zwracają ujemne wartości podczas gdy omega = 0, pewnie błąd w logice testóœ (flow jest zerowany w w symulacji a nie w klasie pewnie dlatego)
