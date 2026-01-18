from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPainter
from PyQt5.QtWidgets import (
    QApplication,
    QGraphicsScene,
    QGraphicsView,
    QVBoxLayout,
    QWidget,
)

from Elementy.Graphic.AparatKierowniczyWidget import AparatKierowniczyWidget
from Elementy.Graphic.PradnicaSynchronicznaWidget import PradnicaSynchronicznaWidget
from Elementy.Graphic.TurbinaWodnaWidget import TurbinaWodnaWidget
from Elementy.Graphic.ZbiornikWidget import ZbiornikWidget


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        # 1. Setup the Layout
        self.setWindowTitle("Elektrownia Wodna - Turbiny")
        self.setGeometry(400, 400, 1000, 900)
        layout = QVBoxLayout(self)

        # 2. Setup the Graphics Scene and View
        self.scene = QGraphicsScene(self)
        self.view = QGraphicsView(self.scene)
        self.view.setRenderHint(QPainter.Antialiasing)
        layout.addWidget(self.view)

        # 3. Add your custom Tank/Aparat
        # Parameters: center_x, center_y, HEIGHT, WIDTH

        self.prad = PradnicaSynchronicznaWidget(100, 100, 100, 200)
        self.scene.addItem(self.prad)

        # Optional: Add a background grid to see the coordinates
        self.scene.setSceneRect(0, 0, 500, 500)


if __name__ == "__main__":
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec_()
