import sys
import traceback

from PyQt6.QtWidgets import QWidget, QApplication


class Fenetre(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Fenetre")
        self.setGeometry(100, 100, 400, 300)

def qt_exception_hook(exctype, value, tb):
    traceback.print_exception(exctype, value, tb)

if __name__ == "__main__":
    sys.excepthook = qt_exception_hook
    app = QApplication([])
    fen = Fenetre()
    fen.show()
    app.exec()
