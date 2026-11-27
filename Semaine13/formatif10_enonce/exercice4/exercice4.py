import sys
import traceback

import pymunk

import math
import sys
import traceback

import pymunk
from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtGui import QPainter, QBrush, QColor, QPen
from PyQt6.QtCore import QTimer, Qt, QRectF, QPointF


class PyMunkBaton(QWidget):
    def __init__(self):
        super().__init__()

        self.W, self.H = 600, 400
        self.setFixedSize(self.W, self.H)

        #Ajoute la Gestion du Timer

        self.init_simulation()

    def init_simulation(self):
        # Espace
        self.space = pymunk.Space()
        #Ajoutez votre code de l'exercice 1

    def update_simulation(self):
        dt = 1 / 60
        self.space.step(dt)
        self.update()

    #Implémentez la methode paintEvent()

def qt_exception_hook(exctype, value, tb):
    traceback.print_exception(exctype, value, tb)

if __name__ == "__main__":
    sys.excepthook = qt_exception_hook
    app = QApplication(sys.argv)
    window = PyMunkBaton()
    window.show()
    sys.exit(app.exec())
