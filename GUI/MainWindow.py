import sys

from PyQt5.QtCore import QPointF, QRectF, Qt
from PyQt5.QtGui import QBrush, QColor, QPainter, QPainterPath, QPen
from PyQt5.QtWidgets import (
    QApplication,
    QGraphicsPathItem,
    QGraphicsRectItem,
    QGraphicsScene,
    QGraphicsView,
    QLabel,
    QSlider,
    QVBoxLayout,
    QWidget,
)

# Importy Twoich własnych modułów
# Upewnij się, że struktura folderów jest zachowana: Elementy/Graphic/
from Elementy.Graphic.AparatKierowniczyWidget import AparatKierowniczyWidget
from Elementy.Graphic.PradnicaSynchronicznaWidget import PradnicaSynchronicznaWidget
from Elementy.Graphic.TurbinaWodnaWidget import TurbinaWodnaWidget
from Elementy.Graphic.ZbiornikWidget import ZbiornikWidget


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        # 1. Konfiguracja okna głównego
        self.setWindowTitle("Symulacja Elektrowni Wodnej")
        self.setGeometry(0, 0, 1000, 600)

        # 2. Setup Layoutu i Widoku
        layout = QVBoxLayout(self)
        self.scene = QGraphicsScene(self)
        self.scene.setSceneRect(0, 0, 800, 600)  # Ustawienie stałego obszaru sceny

        self.view = QGraphicsView(self.scene)
        self.view.setRenderHint(QPainter.Antialiasing)  # Wygładzanie krawędzi
        layout.addWidget(self.view)

        # Parametry zależne od Twojej implementacji: (x, y, wysokosc, szerokość)

        # Zbiornik
        self.tank = ZbiornikWidget(50, 100, 200, 150)

        # Aparat kierowniczy
        self.zaw = AparatKierowniczyWidget(250, 400, 100, 140)

        # Turbina
        self.turb = TurbinaWodnaWidget(450, 400, 100, 100)

        self.pradnica = PradnicaSynchronicznaWidget(750, 400, 40, 40)

        # Dodanie elementów do sceny
        self.scene.addItem(self.tank)
        self.scene.addItem(self.zaw)
        self.scene.addItem(self.turb)
        self.scene.addItem(self.pradnica)
        self.poloczenie()
        self._create_rury_items1()
        self._create_rury_items2()
        # default fill state
        self.update_rury_fill(0)

    def poloczenie(self):
        # 1. Tworzymy ścieżkę (path)
        path = QPainterPath()

        p1 = QPointF(550, 400 + 12)
        p2 = QPointF(710, 400 + 12)
        p3 = QPointF(710, 375 + 12)
        p4 = QPointF(550, 375 + 12)

        # Łączymy punkty w kolejności, tworząc zamknięty prostokąt
        path.moveTo(p1)
        path.lineTo(p2)
        path.lineTo(p3)
        path.lineTo(p4)
        path.closeSubpath()

        # 2. Tworzymy obiekt graficzny
        path_item = QGraphicsPathItem(path)

        # 3. Ustalamy styl linii (Pen)
        pen = QPen(Qt.gray, 2)
        path_item.setPen(pen)

        # 4. USTALAMY WYPEŁNIENIE (Brush)
        # Możesz użyć koloru Qt.gray lub dowolnego innego (np. QColor(200, 200, 200))
        brush = QBrush(Qt.gray)
        path_item.setBrush(brush)

        # 5. Dodajemy element do sceny
        self.scene.addItem(path_item)

    def _create_rury_items1(self):
        # Rury 1 - rysujemy jako zamknięty kształt, aby można było go wypełniać
        path1 = QPainterPath()
        p1 = QPointF(35, 200)
        p2 = QPointF(35, 415)
        p3 = QPointF(180, 415)
        p4 = QPointF(180, 385)
        p5 = QPointF(65, 385)
        p6 = QPointF(65, 200)

        path1.moveTo(p1)
        path1.lineTo(p2)
        path1.lineTo(p3)
        path1.lineTo(p4)
        path1.lineTo(p5)
        path1.lineTo(p6)
        path1.closeSubpath()  # zamykamy aby mieć obszar do wypełnienia

        self.rury1_item = QGraphicsPathItem(path1)
        pen1 = QPen(Qt.black, 2)
        self.rury1_item.setPen(pen1)
        # domyślnie brak wypełnienia
        self.rury1_item.setBrush(QBrush(Qt.transparent))
        self.scene.addItem(self.rury1_item)

    def _create_rury_items2(self):
        # Rury 2 - również zamknięty obszar
        path2 = QPainterPath()
        p1 = QPointF(250 + 70, 415)
        p2 = QPointF(450, 415)
        p3 = QPointF(450, 385)
        p4 = QPointF(250 + 70, 385)

        path2.moveTo(p1)
        path2.lineTo(p2)
        path2.lineTo(p3)
        path2.lineTo(p4)
        path2.closeSubpath()

        self.rury2_item = QGraphicsPathItem(path2)
        pen2 = QPen(Qt.black, 2)
        self.rury2_item.setPen(pen2)
        self.rury2_item.setBrush(QBrush(Qt.transparent))
        self.scene.addItem(self.rury2_item)

    def update_rury_fill(self, value):
        if value > 0:
            blue_brush = QBrush(QColor(0, 128, 255))  # jasny niebieski
            self.rury1_item.setBrush(blue_brush)
            self.rury2_item.setBrush(blue_brush)
        else:
            self.rury1_item.setBrush(QBrush(Qt.transparent))
            self.rury2_item.setBrush(QBrush(Qt.transparent))


# --- Uruchomienie aplikacji ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
