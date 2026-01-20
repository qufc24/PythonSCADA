from PyQt5.QtCore import QPointF, QRectF, Qt
from PyQt5.QtGui import QColor, QPainter, QPainterPath, QPen
from PyQt5.QtWidgets import QApplication, QLabel, QSlider, QVBoxLayout, QWidget

from Elementy.element import Model


class TurbinaWodnaWidget(Model):
    def __init__(self, center_x, center_y, HEIGHT, WIDTH, model=None):
        super().__init__(center_x, center_y, HEIGHT, WIDTH, model)

        self.right_bottom = HEIGHT * 0.66
        self.width = WIDTH
        self.right_top = HEIGHT * 0.33
        self.left_bottom = HEIGHT

    def boundingRect(self):
        # Zwracamy rect zdefiniowany w klasie Element
        return self.rect

    def paint(self, painter, option, widget):
        # Ustawienia rysowania
        painter.setRenderHint(QPainter.Antialiasing)

        # Pobieramy współrzędne z self.rect
        r = self.rect
        cx = r.left() + (r.width() / 2)
        start_y = r.top()

        path = QPainterPath()

        # Definicja punktów w oparciu o geometrię box-a

        p1 = QPointF(cx, start_y)
        p2 = QPointF(cx + self.width, start_y + self.right_top)
        p3 = QPointF(cx + self.width, start_y + self.right_bottom)
        p4 = QPointF(cx, start_y + self.left_bottom)

        path.moveTo(p1)
        path.lineTo(p1)
        path.lineTo(p2)
        path.lineTo(p3)
        path.lineTo(p4)
        path.lineTo(p1)

        # Rysowanie
        pen = QPen(Qt.gray, 4)
        painter.setPen(pen)
        painter.setBrush(Qt.NoBrush)
        painter.drawPath(path)
