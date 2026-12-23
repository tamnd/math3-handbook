"""T5, Chapter 11, fig:lqfm-norms. The norm groups of the seven quadratic extensions of Q_2 as the lines of a plane.

The points are the classes of Q_2^*/Q_2^*2 other than 1. The program computes the seven norm groups from the formula for
the Hilbert symbol and checks the lines of the picture, and that each two points are on exactly one line.
"""

from math import cos, radians, sin

from mhb.figlib import figure

CLASSES = [3, 5, 7, 2, 6, 10, 14]


def split(a):
    return (1, a // 2) if a % 2 == 0 else (0, a)


def symbol(a, b):
    (s, u), (t, w) = split(a), split(b)
    return (-1) ** ((u - 1) // 2 * ((w - 1) // 2) + s * (w * w - 1) // 8 + t * (u * u - 1) // 8)


NORMS = {a: {b for b in CLASSES if symbol(a, b) == 1} for a in CLASSES}
LINES = {5: (3, 5, 7), 2: (7, 14, 2), 14: (2, 6, 3), 6: (3, 10, 14), 10: (7, 10, 6), 7: (2, 10, 5), 3: (5, 14, 6)}
assert all(NORMS[a] == set(line) for a, line in LINES.items()) and len(LINES) == 7
assert all(sum(a in ln and b in ln for ln in LINES.values()) == 1 for a in CLASSES for b in CLASSES if a != b)

R = 2.0   # the radius of the outer circle; the inner circle has the radius 1


def at(r, deg):
    return (r * cos(radians(deg)), r * sin(radians(deg)))


PLACE = {3: at(R, 210), 7: at(R, 90), 2: at(R, 330), 5: at(1, 150), 14: at(1, 30), 6: at(1, 270), 10: (0, 0)}

ALT = ("A triangle with the corners 3, 7 and 2, the points 5, 14 and 6 on its sides and the point 10 in the center. "
       "The side with 3, 5, 7 belongs to the field Q_2(sqrt 5), the side 7, 14, 2 to sqrt 2, the side 2, 6, 3 to "
       "sqrt 14. The line 3, 10, 14 belongs to sqrt 6, the line 7, 10, 6 to sqrt 10, the line 2, 10, 5 to sqrt 7, and "
       "the circle through 5, 14, 6 to sqrt 3.")


@figure("t5-lqfm-norms", size=(3.9, 3.1), alt=ALT)
def plot(c):
    c.view(-2.6, 2.75, -1.45, 2.5)
    for a, (p, _, q) in LINES.items():
        if a != 3:
            c.segment(PLACE[p], PLACE[q], color="ink", width=0.9)
    c.circle((0, 0), 1.0, color="accent", width=1.1)
    for b, p in PLACE.items():
        c.circle(p, 0.21, color="ink", width=0.8, fill="white")
        c.label(p, str(b), pos="center", size="footnotesize", gap=0)
    spots = {5: (-1.36, 1.0, "left"), 2: (1.36, 1.0, "right"), 14: (0.95, -1.27, "center"),
             6: (-0.72, -0.62, "center"), 10: (0.0, 0.52, "center"), 7: (0.72, -0.62, "center"),
             3: (0.62, 0.78, "center")}
    for a, (x, y, pos) in spots.items():
        c.label((x, y), rf"\sqrt{{{a}}}", pos=pos, size="scriptsize", color="accent", gap=0, halo=True)
