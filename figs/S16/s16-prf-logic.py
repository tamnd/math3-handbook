"""S16, Chapter 1, fig:prf-converse and fig:prf-three-lines.

fig:prf-converse: the squares inside the rectangles; a statement "if square, then rectangle" and its converse.
fig:prf-three-lines: three lines AD, BE and CF through one point O, with the angle AOB = 40 and BOC = 75 (exercise).

Method: the angles of the rays are chosen so that AOB = 40 and BOC = 75; the script checks them.
"""
import math

from mhb.figlib import figure


def ray(o, deg, r):
    return (o[0] + r * math.cos(math.radians(deg)), o[1] + r * math.sin(math.radians(deg)))


@figure("s16-prf-converse", size=(2.8, 1.5))
def converse(c):
    c.region([ray((0, 0), t, 1.0) for t in range(0, 360, 6)], color="series1", edge="ink")
    c.circle((0, 0), 1.0, color="ink")
    c.circle((0.4, -0.15), 0.52, color="series2", fill="white")
    c.text((-0.1, 0.55), "rectangles", size="small")
    c.text((0.4, -0.15), "squares", size="small", color="series2")
    c.point((-0.55, -0.35), "R", pos="right")


ANG = {"A": 180, "B": 140, "C": 65}


@figure("s16-prf-three-lines", size=(2.4, 1.8))
def three_lines(c):
    O = (0, 0)
    assert ANG["A"] - ANG["B"] == 40 and ANG["B"] - ANG["C"] == 75
    names = {"A": "D", "B": "E", "C": "F"}
    pos = {"A": "below", "B": "right", "C": "right", "D": "above", "E": "left", "F": "left", "O": 285}
    for k, d in ANG.items():
        p, q = ray(O, d, 1.6), ray(O, d + 180, 1.6)
        c.segment(p, q)
        c.point(ray(O, d, 1.25), k, pos=pos[k])
        c.point(ray(O, d + 180, 1.25), names[k], pos=pos[names[k]])
    c.angle(O, ray(O, ANG["B"], 1), ray(O, ANG["A"], 1), label=r"40^\circ", r=16, color="series1")
    c.angle(O, ray(O, ANG["C"], 1), ray(O, ANG["B"], 1), label=r"75^\circ", r=13, color="series2")
    c.point(O, "O", pos=pos["O"])
