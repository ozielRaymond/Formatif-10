import sys
import traceback

from PyQt6.QtGui import QPainter, QColor, QPixmap
from PyQt6.QtWidgets import QWidget, QApplication


class Fenetre(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Fenetre")
        self.setGeometry(100, 100, 400, 300)
        self.draw_circle =False
        self.background = QPixmap("resources/background.png")

    def paintEvent(self, event):
        print("paint")
        painter = QPainter(self)
        painter.drawPixmap(self.rect(), self.background)
        if self.draw_circle:
            painter.setBrush(QColor("blue"))
            painter.drawEllipse(50, 50, 100, 100)  # cercle bleu

    def mousePressEvent(self, a0):
        self.draw_circle =True
        #il faut demander à Qt de redessiner le widget, ce qui déclenche paintEvent
        self.update()

    def mouseReleaseEvent(self, a0):
        self.draw_circle =False
        #il faut demander à Qt de redessiner le widget, ce qui déclenche paintEvent
        self.update()

def qt_exception_hook(exctype, value, tb):
    traceback.print_exception(exctype, value, tb)


if __name__ == "__main__":
    sys.excepthook = qt_exception_hook
    app = QApplication([])
    fen = Fenetre()
    fen.show()
    app.exec()
