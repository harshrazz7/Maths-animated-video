
from manim import *
import numpy as np


class LinearTransformationsVideo(ThreeDScene):

    def construct(self):

        # -------------------------------
        # HELPERS
        # -------------------------------

        def title_card(text, subtitle=None):
            title = Text(
                text,
                font_size=38,
                weight=BOLD,
                color=BLUE_B
            ).to_edge(UP)

            self.add_fixed_in_frame_mobjects(title)
            self.play(Write(title), run_time=1.5)

            if subtitle:
                sub = Text(
                    subtitle,
                    font_size=23,
                    color=GRAY_B
                ).next_to(title, DOWN, buff=0.25)

                self.add_fixed_in_frame_mobjects(sub)
                self.play(FadeIn(sub), run_time=1)

                return VGroup(title, sub)

            return title

        def remove_title(group):
            self.play(FadeOut(group), run_time=0.8)

        def caption(text, duration=3):
            cap = Text(
                text,
                font_size=22,
                color=WHITE
            )
            cap.to_edge(DOWN)

            self.add_fixed_in_frame_mobjects(cap)
            self.play(FadeIn(cap), run_time=0.5)
            self.wait(duration)
            self.play(FadeOut(cap), run_time=0.5)

        def show_formula(formula, duration=3):
            mob = MathTex(formula, font_size=38)
            mob.move_to(ORIGIN)

            self.add_fixed_in_frame_mobjects(mob)
            self.play(Write(mob), run_time=1.5)
            self.wait(duration)
            self.play(FadeOut(mob), run_time=0.8)

        def make_grid():
            return NumberPlane(
                x_range=[-4, 4, 1],
                y_range=[-3, 3, 1],
                x_length=8,
                y_length=6,
                background_line_style={
                    "stroke_color": BLUE_D,
                    "stroke_width": 1,
                    "stroke_opacity": 0.55
                },
                axis_config={
                    "color": WHITE,
                    "stroke_width": 2
                }
            )

        # -------------------------------
        # SCENE 1: INTRODUCTION
        # -------------------------------

        self.set_camera_orientation(
            phi=65 * DEGREES,
            theta=-45 * DEGREES,
            zoom=0.85
        )

        title = Text(
            "LINEAR TRANSFORMATIONS",
            font_size=44,
            weight=BOLD,
            color=BLUE_B
        )

        subtitle = Text(
            "Understanding how matrices transform space",
            font_size=24,
            color=GRAY_B
        ).next_to(title, DOWN, buff=0.4)

        intro = VGroup(title, subtitle)

        self.add_fixed_in_frame_mobjects(intro)
        self.play(Write(title), run_time=2)
        self.play(FadeIn(subtitle), run_time=1.5)
        self.wait(3)
        self.play(FadeOut(intro))

        caption(
            "What happens when a matrix acts on a vector?",
            3
        )

        # -------------------------------
        # SCENE 2: BASIC CONCEPT
        # -------------------------------

        heading = title_card(
            "WHAT IS A LINEAR TRANSFORMATION?",
            "A function that maps vectors to new vectors"
        )

        formula = MathTex(
            r"T(\mathbf{x})=A\mathbf{x}",
            font_size=48,
            color=YELLOW
        )

        self.add_fixed_in_frame_mobjects(formula)
        self.play(Write(formula), run_time=2)
        self.wait(3)
        self.play(FadeOut(formula))

        caption(
            "A matrix acts on a vector and produces a transformed vector.",
            4
        )

        remove_title(heading)

        # -------------------------------
        # SCENE 3: VISUAL INTUITION
        # -------------------------------

        heading = title_card(
            "VISUALISING A TRANSFORMATION",
            "Watch the coordinate grid change"
        )

        grid = make_grid()

        x_vector = Arrow(
            ORIGIN,
            RIGHT,
            buff=0,
            color=RED,
            stroke_width=6
        )

        y_vector = Arrow(
            ORIGIN,
            UP,
            buff=0,
            color=GREEN,
            stroke_width=6
        )

        x_label = MathTex(r"\mathbf{e}_1", color=RED)
        y_label = MathTex(r"\mathbf{e}_2", color=GREEN)

        x_label.next_to(x_vector.get_end(), DOWN)
        y_label.next_to(y_vector.get_end(), LEFT)

        basis = VGroup(x_vector, y_vector, x_label, y_label)

        self.play(Create(grid), run_time=2)
        self.play(
            GrowArrow(x_vector),
            GrowArrow(y_vector),
            FadeIn(x_label),
            FadeIn(y_label),
            run_time=2
        )

        caption(
            "The two basis vectors define the coordinate system.",
            4
        )

        remove_title(heading)

        # -------------------------------
        # SCENE 4: STRETCHING
        # -------------------------------

        heading = title_card(
            "TRANSFORMATION 1: STRETCHING",
            "Scaling space along the x-axis"
        )

        stretch_matrix = np.array([
            [2, 0, 0],
            [0, 1, 0],
            [0, 0, 1]
        ])

        matrix_text = MathTex(
            r"A_1=\begin{bmatrix}2&0\\0&1\end{bmatrix}",
            font_size=34,
            color=YELLOW
        )

        self.add_fixed_in_frame_mobjects(matrix_text)
        matrix_text.to_corner(UL).shift(DOWN * 0.8)

        self.play(FadeIn(matrix_text))

        self.play(
            ApplyMatrix(stretch_matrix, grid),
            ApplyMatrix(stretch_matrix, x_vector),
            ApplyMatrix(stretch_matrix, y_vector),
            run_time=3
        )

        caption(
            "The x-coordinate doubles, while the y-coordinate stays unchanged.",
            4
        )

        self.play(FadeOut(matrix_text))
        remove_title(heading)

        # -------------------------------
        # SCENE 5: SHEARING
        # -------------------------------

        heading = title_card(
            "TRANSFORMATION 2: SHEARING",
            "A slanted transformation of space"
        )

        shear_matrix = np.array([
            [1, 1, 0],
            [0, 1, 0],
            [0, 0, 1]
        ])

        shear_text = MathTex(
            r"A_2=\begin{bmatrix}1&1\\0&1\end{bmatrix}",
            font_size=34,
            color=YELLOW
        )

        self.add_fixed_in_frame_mobjects(shear_text)
        shear_text.to_corner(UL).shift(DOWN * 0.8)

        self.play(FadeIn(shear_text))

        self.play(
            ApplyMatrix(shear_matrix, grid),
            ApplyMatrix(shear_matrix, x_vector),
            ApplyMatrix(shear_matrix, y_vector),
            run_time=3
        )

        caption(
            "Shearing shifts points horizontally based on their vertical position.",
            4
        )

        self.play(FadeOut(shear_text))
        remove_title(heading)

        # -------------------------------
        # SCENE 6: WORKED EXAMPLE
        # -------------------------------

        heading = title_card(
            "WORKED EXAMPLE",
            "Applying a matrix to a vector"
        )

        example = VGroup(
            MathTex(
                r"\mathbf{v}=\begin{bmatrix}1\\2\end{bmatrix}",
                font_size=38
            ),
            MathTex(
                r"A=\begin{bmatrix}1&1\\0&1\end{bmatrix}",
                font_size=38
            ),
            MathTex(
                r"A\mathbf{v}="
                r"\begin{bmatrix}1&1\\0&1\end{bmatrix}"
                r"\begin{bmatrix}1\\2\end{bmatrix}",
                font_size=34
            ),
            MathTex(
                r"=\begin{bmatrix}3\\2\end{bmatrix}",
                font_size=42,
                color=GREEN
            )
        ).arrange(DOWN, buff=0.45)

        self.add_fixed_in_frame_mobjects(example)
        self.play(FadeIn(example), run_time=2)
        self.wait(4)

        caption(
            "The vector one, two becomes three, two after the shear.",
            3
        )

        self.play(FadeOut(example))
        remove_title(heading)

        # -------------------------------
        # SCENE 7: ROTATION
        # -------------------------------

        heading = title_card(
            "TRANSFORMATION 3: ROTATION",
            "Rotating vectors around the origin"
        )

        rotation_matrix = np.array([
            [0, -1, 0],
            [1, 0, 0],
            [0, 0, 1]
        ])

        rotation_text = MathTex(
            r"R=\begin{bmatrix}0&-1\\1&0\end{bmatrix}",
            font_size=38,
            color=YELLOW
        )

        self.add_fixed_in_frame_mobjects(rotation_text)
        rotation_text.to_corner(UL).shift(DOWN * 0.8)

        self.play(FadeIn(rotation_text))

        self.play(
            ApplyMatrix(rotation_matrix, grid),
            ApplyMatrix(rotation_matrix, x_vector),
            ApplyMatrix(rotation_matrix, y_vector),
            run_time=3
        )

        caption(
            "This matrix rotates vectors by ninety degrees counterclockwise.",
            4
        )

        self.play(FadeOut(rotation_text))
        remove_title(heading)

        # -------------------------------
        # SCENE 8: DETERMINANT
        # -------------------------------

        heading = title_card(
            "DETERMINANT AND AREA",
            "How transformations affect area"
        )

        determinant_formula = MathTex(
            r"\det(A)=ad-bc",
            font_size=48,
            color=YELLOW
        )

        self.add_fixed_in_frame_mobjects(determinant_formula)
        self.play(Write(determinant_formula), run_time=2)
        self.wait(3)
        self.play(FadeOut(determinant_formula))

        area_examples = VGroup(
            MathTex(r"\det(A)=2", color=GREEN),
            Text("Area doubles", font_size=27),
            MathTex(r"\det(A)=1", color=BLUE),
            Text("Area remains unchanged", font_size=27),
            MathTex(r"\det(A)=0", color=RED),
            Text("Area collapses to zero", font_size=27)
        ).arrange(DOWN, buff=0.3)

        self.add_fixed_in_frame_mobjects(area_examples)
        self.play(FadeIn(area_examples), run_time=2)
        self.wait(5)
        self.play(FadeOut(area_examples))

        caption(
            "The absolute value of the determinant tells us the area scale factor.",
            4
        )

        remove_title(heading)

        # -------------------------------
        # SCENE 9: SUMMARY
        # -------------------------------

        heading = title_card(
            "KEY TAKEAWAYS",
            "What we learned"
        )

        points = VGroup(
            Text("1. Matrices transform vectors.", font_size=27),
            Text("2. Transformations can stretch, shear and rotate.", font_size=27),
            Text("3. The determinant describes area scaling.", font_size=27),
            Text("4. Linear transformations preserve linear structure.", font_size=27)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5)

        self.add_fixed_in_frame_mobjects(points)
        self.play(FadeIn(points), run_time=2)
        self.wait(6)
        self.play(FadeOut(points))

        remove_title(heading)

        # -------------------------------
        # SCENE 10: END CREDITS
        # -------------------------------

        final_title = Text(
            "THANK YOU",
            font_size=54,
            weight=BOLD,
            color=BLUE_B
        )

        final_subtitle = Text(
            "Linear Transformations",
            font_size=28
        ).next_to(final_title, DOWN, buff=0.4)

        credits = Text(
            "Educational Mathematics Animation",
            font_size=21,
            color=GRAY_B
        ).next_to(final_subtitle, DOWN, buff=0.5)

        ending = VGroup(
            final_title,
            final_subtitle,
            credits
        )

        self.add_fixed_in_frame_mobjects(ending)
        self.play(Write(final_title), run_time=2)
        self.play(
            FadeIn(final_subtitle),
            FadeIn(credits),
            run_time=2
        )
        self.wait(5)
        self.play(FadeOut(ending), run_time=2)

