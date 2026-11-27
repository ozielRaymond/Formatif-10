import sys
import traceback

from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtGui import QPainter, QPixmap, QBrush, QPen, QColor
from PyQt6.QtCore import QTimer, Qt


class SunWindow(QWidget):
    def __init__(self):
        super().__init__()

        # Taille du widget
        self.W, self.H = 600, 400
        self.setFixedSize(self.W, self.H)

        # Image de fond
        self.background = QPixmap("resources/32557.jpg")  # chemin vers ton image

        # Timer pour l'animation
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_simulation)
        self.timer.start(16)  # ~60 FPS

        # les parametres du soleil...qui pourraient etre dans un modele!
        self.sun_x = 0.0
        self.sun_y = self.H / 4
        self.sun_r = 30

    def update_simulation(self):
        self.update_sun_pos()
        self.update()  # déclenche paintEvent

    def paintEvent(self, event):
        print("PAINT")
        painter = QPainter(self)

        # Dessiner le fond
        painter.drawPixmap(self.rect(), self.background)

        # Dessiner un 2eme soleil
        # Récupérer la position du soleil en vue de l'animation
        x = int(self.sun_x)
        y = int(self.sun_y)

        painter.setBrush(QBrush(Qt.GlobalColor.yellow))
        painter.drawEllipse(x - self.sun_r, y - self.sun_r, 2 * self.sun_r, 2 * self.sun_r)

    def update_sun_pos(self):
        # Gere le déplacement du soleil...
        if self.sun_x > self.W + 50:
            self.sun_x = - 50
        self.sun_x += 1
        if self.sun_x < self.W / 2:
            self.sun_y -= 1 / 10
        else:
            self.sun_y += 1 / 10


# --- App Qt ---
def qt_exception_hook(exctype, value, tb):
    traceback.print_exception(exctype, value, tb)

if __name__ == "__main__":
    sys.excepthook = qt_exception_hook
    app = QApplication(sys.argv)
    window = SunWindow()
    window.show()
    sys.exit(app.exec())
