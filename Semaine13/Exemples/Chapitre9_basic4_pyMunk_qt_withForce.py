import math
import sys
import traceback

import pymunk
from pymunk import Vec2d
from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtGui import QPainter, QBrush
from PyQt6.QtCore import QTimer, Qt, QPointF


class PyMunkBasicWidget(QWidget):
    def __init__(self):
        super().__init__()

        self.W, self.H = 600, 400
        self.setFixedSize(self.W, self.H)

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_simulation)
        self.timer.start(16)

        self.init_simulation()

    def init_simulation(self):
        # Espace
        self.space = pymunk.Space()
        self.space.gravity = (0, -900)
        #self.space.damping=0.6

        # --- SOL -------------------------------------------------
        # Segment statique de (0, 50) à (600, 50)
        ground_y = 50
        #le static_body évite de créer un corps dynamique pour le sol, il est fixe
        ground_shape = pymunk.Segment(self.space.static_body,
                                (0, ground_y),
                                (600, ground_y),
                                2)
        ground_shape.elasticity = 0.8
        ground_shape.friction = 0.8
        self.space.add(ground_shape)

        # --- BOULE -----------------------------------------------
        mass = 5
        self.ball_radius = 20
        # L'objet physique de la balle est créé avec un corps dynamique et une forme circulaire
        self.ball_body = pymunk.Body(mass, pymunk.moment_for_circle(mass, 0, self.ball_radius))
        self.ball_body.position = (200, 300)
        # L'objet forme de la balle est créé avec un cercle et associé au corps dynamique
        ball_shape = pymunk.Circle(self.ball_body, self.ball_radius)
        ball_shape.elasticity = 0.8
        ball_shape.friction =0.8
        self.ball_body.apply_impulse_at_local_point((400, 0),(0,20))

        self.space.add(self.ball_body, ball_shape)

        # Collision types
        ball_shape.collision_type = 1  # balle
        ground_shape.collision_type = 2  # sol
        self.space.on_collision(1, 2, begin=self.on_ball_hit_ground)

    def on_ball_hit_ground(self, arbiter, space, data):
        print("Collision avec le sol !")

    def update_simulation(self):
        dt = 1 / 60
        self.space.step(dt)
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        #Améliore l'affichage des diagonales trop pixelisées
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Repère pymunk : origine en bas à gauche, Y vers le haut
        painter.translate(0, self.H)
        painter.scale(1, -1)

        # --- Dessine le sol ---
        painter.setBrush(Qt.GlobalColor.gray)
        painter.drawRect(0, 0, self.W, 50)

        # --- Dessine la balle ---
        center = QPointF(self.ball_body.position.x, self.ball_body.position.y)
        painter.setBrush(Qt.GlobalColor.red)
        painter.drawEllipse(center, self.ball_radius, self.ball_radius)

        # --- Décoration rotation (ligne orientée) ---
        self.draw_radius(painter, self.ball_body.angle, center)

    def draw_radius(self, painter, angle, center: QPointF):
        painter.setPen(Qt.GlobalColor.white)
        #Autre approche ici on va deplacer le painter et l'orienter
        painter.translate(center)
        painter.rotate(math.degrees(angle))
        #On dessine dans le nouveau repère
        painter.drawLine(0,0,int(self.ball_radius * 0.8),0)

def qt_exception_hook(exctype, value, tb):
    traceback.print_exception(exctype, value, tb)

if __name__ == "__main__":
    sys.excepthook = qt_exception_hook
    app = QApplication(sys.argv)
    window = PyMunkBasicWidget()
    window.show()
    sys.exit(app.exec())
