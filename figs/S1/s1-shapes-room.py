"""S1, Chapter 10, fig:shapes-room. A room: flat shapes on the wall, solid shapes on the table.

Method: each thing in the room is drawn from a list that gives its shape; the code counts the shapes of each kind on the wall and on the table and checks the counts that the text uses.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

FLAGS = 5


ALT = ("A room. On the wall hang a string of 5 small triangle flags, a window of two tall panes, a round clock and "
       "a square picture of a flower. On the table stand a cube, a cylinder, a ball and a cone.")


@figure("s1-shapes-room", alt=ALT)
def tikz(_canvas) -> str:
    o = frame_box(0, 0, 13.2, 6.4, "ink", width="1pt", fill="accent!5")
    o += f"\\draw[ink,{LINE}] {pt(0, 1.0)} -- {pt(13.2, 1.0)};\n"
    wall = []
    # the string of flags along the top of the wall
    o += f"\\draw[muted,{LINE}] {pt(0.3, 6.0)} .. controls {pt(2.0, 5.55)} .. {pt(3.9, 6.0)};\n"
    for k in range(FLAGS):
        x = 0.55 + k * 0.7
        y = 5.93 - 0.25 * math.sin(math.pi * (k + 0.5) / FLAGS)
        o += poly([(x, y), (x + 0.5, y), (x + 0.25, y - 0.6)], "accent!45", "0.8pt")
        wall.append("triangle")
    # the window
    o += poly([(4.6, 3.9), (7.4, 3.9), (7.4, 5.9), (4.6, 5.9)], "white", "1.2pt")
    o += f"\\draw[ink,{LINE}] {pt(6.0, 3.9)} -- {pt(6.0, 5.9)};\n"
    wall.append("rectangle")
    # the clock
    o += clock(9.4, 4.6, 3, 0, r=0.85, numbers=False)
    wall.append("circle")
    # the picture
    o += poly([(11.0, 3.8), (12.6, 3.8), (12.6, 5.4), (11.0, 5.4)], "white", "1.2pt")
    o += flower(11.8, 4.85, 1.2)
    wall.append("square")
    # the table
    o += f"\\fill[muted!40,draw=ink,{LINE}] {pt(1.0, 2.0)} rectangle {pt(8.2, 2.25)};\n"
    o += f"\\fill[muted!40,draw=ink,{LINE}] {pt(1.3, 1.0)} rectangle {pt(1.55, 2.0)};\n"
    o += f"\\fill[muted!40,draw=ink,{LINE}] {pt(7.65, 1.0)} rectangle {pt(7.9, 2.0)};\n"
    table = []
    o += solid_cube(1.5, 2.25, 1.1)
    table.append("cube")
    o += solid_cylinder(3.6, 2.25, 0.45, 1.2, "accent!35")
    table.append("cylinder")
    o += solid_sphere(5.0, 2.8, 0.55, "accent!45")
    table.append("sphere")
    o += solid_cone(6.9, 2.25, 0.5, 1.4, "accent!30")
    table.append("cone")
    check_count("flat shapes on the wall", len(wall), 8)
    check_count("triangles on the wall", wall.count("triangle"), FLAGS)
    check_count("solid shapes on the table", len(table), 4)
    return scaled(o, SCALE)
