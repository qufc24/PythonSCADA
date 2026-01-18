from element import Proces


class TurbinaWodna(Proces):
    def __init__(self, flow):
        super().__init__()
        self.flow = flow
        self.speed = 0.0
        self.power = 0.0
        self.temperature = 20.0

    def update(self, flow, dt):
        self.speed = flow * 0.1
        self.power = flow * self.speed * 0.05
        self.temperature += self.power * 0.001 * dt
