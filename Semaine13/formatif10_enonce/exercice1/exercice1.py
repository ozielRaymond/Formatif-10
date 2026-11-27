import sys
import traceback

import pymunk

class Exercice1:
    def __init__(self):
        super().__init__()

        self.init_simulation()

    def init_simulation(self):
        # Espace
        self.space = pymunk.Space()
        #on met la gravité vers le bas!
        self.space.gravity = (0, -900)

        # --- SOL -------------------------------------------------
        # Segment statique de (0, 50) à (600, 50)
        ground_y = 50
        #le static_body évite de créer un corps dynamique pour le sol, il est fixe
        ground_shape = pymunk.Segment(self.space.static_body,
                                (0, ground_y),
                                (600, ground_y),
                                10)
        #on met l'élasticité du sol pour que la balle rebondisse mais soit amortie
        ground_shape.elasticity = 0.8
        self.space.add(ground_shape)

        # --- BATON -----------------------------------------------
        masse = 5
        baton_longueur = 40
        ext1, ext2, radius = (-baton_longueur / 2, 0), (baton_longueur / 2, 0), 2
        moment = pymunk.moment_for_segment(masse, ext1, ext2, radius)
        self.baton_body = pymunk.Body(masse, moment)
        self.baton_body.position = (200, 300)
        baton_shape = pymunk.Segment(self.baton_body, ext1, ext2, radius)
        baton_shape.elasticity = 0.8

        self.space.add(self.baton_body, baton_shape)

        # mass = 5
        # self.ball_radius = 20

        # self.ball_body = pymunk.Body(mass, pymunk.moment_for_circle(mass, 0, self.ball_radius))
        # self.ball_body.position = (200, 300)
        # ball_shape = pymunk.Circle(self.ball_body, self.ball_radius)
        # on met l'élasticité de la balle pour que la balle rebondisse mais soit amortie
        # ball_shape.elasticity = 0.8

        # self.space.add(self.ball_body, ball_shape)

    def update_simulation(self,step):
        dt = 1 / 60
        self.space.step(dt)
        print(f"Step {step}: Baton position: {self.baton_body.position } ")


def qt_exception_hook(exctype, value, tb):
    traceback.print_exception(exctype, value, tb)

if __name__ == "__main__":
    sys.excepthook = qt_exception_hook
    simul = Exercice1()
    for step in range(200):
        simul.update_simulation(step)

