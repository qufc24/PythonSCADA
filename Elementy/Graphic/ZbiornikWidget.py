from PyQt5.QtCore import QPointF, Qt
from PyQt5.QtGui import QPainter, QPainterPath, QPen

from Elementy.element import Model


class ZbiornikWidget(Model):
    def __init__(self, center_x, center_y, HEIGHT, WIDTH, model=None):
        super().__init__(center_x, center_y, HEIGHT, WIDTH, model)

        self.width_top = WIDTH * 0.8
        self.width_mid = WIDTH
        self.width_bot = WIDTH * 0.6
        self.top_trapez_h = HEIGHT * 0.2
        self.rect_h = HEIGHT * 0.6
        self.total_tank_height = HEIGHT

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

        # Definicja punktów w oparciu o geometrię boxa

        p1_ml = QPointF(cx - self.width_mid / 2, start_y + self.top_trapez_h)
        p1_mr = QPointF(cx + self.width_mid / 2, start_y + self.top_trapez_h)

        p2_bl = QPointF(
            cx - self.width_mid / 2, start_y + self.top_trapez_h + self.rect_h
        )
        p2_br = QPointF(
            cx + self.width_mid / 2, start_y + self.top_trapez_h + self.rect_h
        )

        p3_bl = QPointF(cx - self.width_bot / 2, start_y + self.total_tank_height)
        p3_br = QPointF(cx + self.width_bot / 2, start_y + self.total_tank_height)

        path.moveTo(p1_mr)
        path.lineTo(p1_mr)
        path.lineTo(p2_br)
        path.lineTo(p3_br)
        path.lineTo(p3_bl)
        path.lineTo(p2_bl)
        path.lineTo(p1_ml)

        # Rezygnujemy z closeSubpath(), aby góra pozostała niedomknięta

        # Rysowanie
        pen = QPen(Qt.gray, 4)
        painter.setPen(pen)
        painter.setBrush(Qt.NoBrush)
        painter.drawPath(path)
