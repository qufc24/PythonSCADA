from PyQt5.QtCore import QRectF
from PyQt5.QtWidgets import QGraphicsItem


# Graficzna reprezentacja
class Model(QGraphicsItem):
    def __init__(self, center_x, center_y, HEIGHT, WIDTH, model=None):
        super().__init__()
        self.rect = QRectF(
            QRectF(center_x - WIDTH / 2, center_y - HEIGHT / 2, WIDTH, HEIGHT)
        )
        self.model = model

    def bounds(self):
        return self.rect

    def draw(self, event):
        pass


# Logika procesów
class Proces:
    def __init__(self, active=False):
        self.active = active

    def update(self, dt):
        raise NotImplementedError


# Klasy pomocznicze (obliczanie logiki)
class Integrator:
    # Blok 1/s
    def __init__(self, initial=0.0):
        self.state = initial

    def update(self, value, dt):
        self.state += value * dt
        return self.state


class Opoznienie:
    # sygnał wejściowy / (1 + sT)  <-
    def __init__(self, T, initial=0.0):
        self.T = T
        self.state = initial

    def update(self, xi, dt):
        self.state += (dt / self.T) * (xi - self.state)
        return self.state
