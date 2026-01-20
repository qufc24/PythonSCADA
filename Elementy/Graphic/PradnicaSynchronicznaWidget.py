from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPainter, QPen

from Elementy.element import Model


class PradnicaSynchronicznaWidget(Model):
    def __init__(self, center_x, center_y, HEIGHT, WIDTH, model=None):
        super().__init__(center_x, center_y, HEIGHT, WIDTH, model)
        self.radius = min(HEIGHT, WIDTH)
        self.center_x = center_x
        self.center_y = center_y

    def boundingRect(self):
        # Zwracamy rect zdefiniowany w klasie Element
        return self.rect

    def paint(self, painter, option, widget):
        painter.setPen(QPen(Qt.black, 2))
        painter.setRenderHint(QPainter.Antialiasing)

        painter.drawEllipse(
            self.center_x - self.radius,
            self.center_y - self.radius,
            2 * self.radius,
            2 * self.radius,
        )

        # Napis PS
        font = painter.font()
        font.setBold(True)
        font.setPointSize(int(self.radius * 0.5))
        painter.setFont(font)
        painter.drawText(self.rect, Qt.AlignCenter, "PS")
