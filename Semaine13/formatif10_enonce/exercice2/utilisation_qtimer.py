import sys
import traceback

from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel
from PyQt6.uic import loadUi


class View(QMainWindow):
    startPushButton:QPushButton
    stopPushButton:QPushButton
    messageLabel:QLabel

    def __init__(self):
        super().__init__()
        loadUi("ui/view.ui", self)


def qt_exception_hook(exctype, value, tb):
    traceback.print_exception(exctype, value, tb)

if __name__ == "__main__":
    sys.excepthook = qt_exception_hook
    app = QApplication(sys.argv)

    view = View()
    view.show()

    sys.exit(app.exec())
