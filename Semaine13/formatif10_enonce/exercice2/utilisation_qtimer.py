import sys
import traceback

from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel
from PyQt6.QtCore import QTimer
from PyQt6.uic import loadUi
# from pymunk.examples.colors_pyglet_batch import update


class View(QMainWindow):
    startPushButton:QPushButton
    stopPushButton:QPushButton
    messageLabel:QLabel

    def __init__(self):
        super().__init__()
        loadUi("ui/view.ui", self)
        self.index_start = 0
        self.timer = QTimer()
        self.startPushButton.clicked.connect(lambda : self.timer.start(1000))
        self.stopPushButton.clicked.connect(lambda : self.timer.stop())
        self.timer.timeout.connect(self.update_label)

    def update_label(self):
        self.index_start +=1
        self.messageLabel.setText(str(self.index_start))


def qt_exception_hook(exctype, value, tb):
    traceback.print_exception(exctype, value, tb)

if __name__ == "__main__":
    sys.excepthook = qt_exception_hook
    app = QApplication(sys.argv)

    view = View()
    view.show()

    sys.exit(app.exec())
