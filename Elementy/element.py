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
    def __init__(self):
        self.active = False

    def update(self, dt):
        pass
