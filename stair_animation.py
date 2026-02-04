from manim import *

class SquareTriangle(MovingCameraScene):
    def construct(self):
        CAMERA_SCALE = 0.4
        ZOOM_SCALE = 0.01
        frame = self.camera.frame
        

        stroke_width = 1
        sq_side_length = 4
        nb_of_stairs_max = 256
        angle = ValueTracker(0)

        square = Square(side_length=sq_side_length)
        square.set_stroke(width=stroke_width)
        square_rich = Square(side_length=sq_side_length)
        frame.scale(1).move_to(square.get_center())

        triangle = VMobject().set_points_as_corners([square_rich.get_corner(corner) for corner in [UL, DL, DR, UL]])
        triangle.set_stroke(WHITE, 1)
        triangle.set_fill(YELLOW, 5)

        escalier_initial = VMobject()
        escalier_initial.start_new_path(square_rich.get_corner(UL))
        escalier_initial.add_line_to(square_rich.get_corner(UR))
        escalier_initial.add_line_to(square_rich.get_corner(DR))
        escalier_initial.set_stroke(WHITE, stroke_width)
        escalier_initial_rich = VGroup(
            Line(start=square_rich.get_corner(UL), end=square_rich.get_corner(UR)),
            Line(start=square_rich.get_corner(UR), end=square_rich.get_corner(DR)),
        )
        escalier_initial_rich.match_style(escalier_initial)
        
        hypotenuse = Line(start=escalier_initial.get_start(), end=escalier_initial.get_end())
        hypotenuse.set_stroke(BLUE, 5*stroke_width).set_z_index(2)
        
        
        #
        escalier_gr = VGroup(*[
            self.get_escalier(square_rich, nb_of_stairs, 3*stroke_width) for nb_of_stairs in [2**k for k in range(int(np.log2(nb_of_stairs_max)))]
        ])
        escalier_gr.set_z_index(1)
        
        target_line = Line(start=square_rich.get_corner(UL), end=square_rich.get_corner(UL)+2*square_rich.get_width()*RIGHT)
        target_line.match_style(escalier_initial)
        target_line.shift(0.1*UP)

        self.add(triangle, hypotenuse, escalier_gr[0])
        self.wait(0.5)

        for k in range(6):
            self.add_sound("click.wav")
            self.play(
                ReplacementTransform(escalier_gr[k], escalier_gr[k+1]),
                run_time=1.5
            )
            self.wait(0.2)
        self.wait()


    def get_escalier(self, square, nb_of_stairs, stroke_width=1, color=RED):
        side = square.get_width()
        starting_point = square.get_corner(UL)
        escalier = VMobject()
        escalier.start_new_path(starting_point)
        for k in range(nb_of_stairs):
            last_point = escalier.get_end()
            right_corner = last_point + 1/nb_of_stairs * side * RIGHT
            down_corner = right_corner + 1/nb_of_stairs * side * DOWN
            escalier.add_line_to(right_corner)
            escalier.add_line_to(down_corner)
        escalier.set_stroke(color, stroke_width)
        return escalier
