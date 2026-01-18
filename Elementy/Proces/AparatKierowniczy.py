from element import Proces


class AparatKierowniczy(Proces):
    def __init__(self):
        self.angle = 0.0  # 0–100 %
        self.max_flow = 100.0

    @property
    def flow(self):
        return self.max_flow * (self.angle / 100.0)

    def set_angle(self, value):
        self.angle = max(0, min(100, value))
