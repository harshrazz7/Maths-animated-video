
from manim import *

class First3DAnimation(ThreeDScene):

    def construct(self):

        self.camera.background_color = "#101827"

        axes = ThreeDAxes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            z_range=[-3, 3, 1],
            x_length=6,
            y_length=6,
            z_length=6
        )

        cube = Cube(
            side_length=2,
            fill_color=BLUE,
            fill_opacity=0.35,
            stroke_color=WHITE
        )

        self.set_camera_orientation(
            phi=65 * DEGREES,
            theta=-45 * DEGREES
        )

        self.play(Create(axes), run_time=2)
        self.play(Create(cube), run_time=2)

        self.begin_ambient_camera_rotation(rate=0.3)
        self.wait(5)
        self.stop_ambient_camera_rotation()

        self.wait(2)
