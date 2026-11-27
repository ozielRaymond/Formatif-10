import sys
import traceback

from PyQt6.QtGui import QMouseEvent, QPainter, QBrush, QColor
from PyQt6.QtWidgets import QWidget, QApplication
from PyQt6.QtCore import Qt


class Fenetre(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Fenetre")
        self.setGeometry(100, 100, 400, 300)
        self.rectangle_pos = None

    def paintEvent(self, a0):
        if self.rectangle_pos is None:
            x = 10
            y = 50

        else:
            x = self.rectangle_pos.x()
            y = self.rectangle_pos.y()

        painter = QPainter(self)
        painter.setBrush(QBrush(Qt.GlobalColor.blue))
        painter.drawRect(x, y, 30, 30)

    def mousePressEvent(self, a0:QMouseEvent):
        self.rectangle_pos = a0.position().toPoint()
        self.paintEvent(None)
        self.update()


def qt_exception_hook(exctype, value, tb):
    traceback.print_exception(exctype, value, tb)

if __name__ == "__main__":
    sys.excepthook = qt_exception_hook
    app = QApplication([])
    fen = Fenetre()
    fen.show()
    app.exec()
