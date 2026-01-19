from Elementy.element import Proces


class AparatKierowniczy(Proces):
    def __init__(self, max_flow=800.0):
        super().__init__()
        self.angle = 100  # w %
        self.max_flow = max_flow  # w dm^3

    @property
    def flow(self):
        return self.max_flow * (self.angle / 100.0)

    def set_angle(self, value):
        self.angle = max(0.0, min(100.0, value))
