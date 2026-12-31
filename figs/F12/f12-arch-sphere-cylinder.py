"""F12, Chapter 4, fig:arch-sphere-cylinder. The figure on the tomb of Archimedes (Cicero, Tusculan Disputations
V.23, in Yonge 1888, p. 187) and the result it records (Heath 1897, p. 1 and p. 41): a sphere of radius r in a
cylinder of radius r and height 2r, with the cone of the same base and height. The program checks the volume
ratio 2 : 3 : 1."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

r = 1.0
sphere = 4 * math.pi * r ** 3 / 3
cylinder = math.pi * r ** 2 * (2 * r)
cone = math.pi * r ** 2 * (2 * r) / 3
assert math.isclose(sphere / cone, 2) and math.isclose(cylinder / cone, 3)
assert math.isclose(4 * math.pi * r ** 2 * 1.5, 2 * math.pi * r * 2 * r + 2 * math.pi * r ** 2)
box = [(-r, -r), (r, -r), (r, r), (-r, r)]
apex = (0.0, r)
tri = [(-r, -r), (r, -r), apex]

ALT = ("A cross-section through the axis. A square of side 2r stands for the cylinder. A circle of radius r "
       "touches all four sides and stands for the sphere. A triangle with its base on the bottom side and its "
       "apex at the middle of the top side stands for the cone.")


@figure("f12-arch-sphere-cylinder", size=(2.0, 2.0), aspect="equal", alt=ALT)
def draw(cv):
    cv.region(box, color="series1")
    cv.circle((0.0, 0.0), r, color="ink", width=style.CURVE)
    cv.region(tri, color="series2")
    cv.polygon(box, color="ink", width=style.VECTOR)
    cv.polygon(tri, color="ink", width=style.CTRL, dash="dashed")
    cv.segment((0.0, 0.0), (0.0, -r), color="ink", width=style.CTRL)
    cv.point((0.0, 0.0), "O", pos="above right")
    cv.label((0.0, -r / 2), "r", pos="right")
