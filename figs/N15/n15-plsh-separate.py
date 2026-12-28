"""N15, Chapter 4, fig:plsh-separate. The polydiscs in the proof of Hartogs' theorem, for n = 2 and R = 1.

The program checks the inclusions of the proof for the point p = 0.2.
"""

import numpy as np

from mhb.figlib import WIDE, figure

R, P, S = 1.0, 0.2, 0.05
assert abs(P) < R / 4
assert P + 0.75 * R <= R and P - 0.75 * R >= -R
assert P - 3 * R / 8 < -R / 8 and P + 3 * R / 8 > R / 8
assert np.isclose(3 / 8 * 2, 3 / 4)

ALT = ("Two copies of a square with the center 0. Left: a wide band with the full height of the square is lightly "
       "shaded. A thin dark band with the full height stands in the middle of the wide band, around the point p, a "
       "little to the right of 0. Right: a rectangle with half the height of the square, centered at p, is shaded. A "
       "small dark square around the point 0 lies in it.")


def box(x0, x1, y):
    return [(x0, -y), (x1, -y), (x1, y), (x0, y)]


@figure("n15-plsh-separate", size=(WIDE, 2.2), panels=2, alt=ALT)
def separate(a, b):
    a.region(box(P - 0.75, P + 0.75, R), k=0.86)
    a.region(box(P - S, P + S, R), k=0.4, edge="accent", width=0.8)
    b.region(box(P - 0.375, P + 0.375, 0.5), k=0.8, edge="accent", width=0.8)
    b.region(box(-0.125, 0.125, 0.125), k=0.5, edge="ink", width=0.8)
    for c in (a, b):
        c.view(-1.3, 1.65, -1.25, 1.35)
        c.path(box(-R, R, R), color="ink", width=0.8, closed=True)
        c.path([(-1.12, 0), (1.18, 0)], color="muted", width=0.5, arrow="->")
        c.path([(0, -1.12), (0, 1.18)], color="muted", width=0.5, arrow="->")
        c.label((1.18, 0), r"\operatorname{Re} z_1", pos="right", size="footnotesize")
        c.label((0, 1.18), r"\operatorname{Re} z_2", pos="right", size="footnotesize")
        c.point((P, 0), r=1.8)
    a.label((P + S, 0), "p", pos="below right")
    b.label((P, 0), "p", pos="below right")
    b.point((0, 0), r=1.6)
    b.label((-0.08, -0.25), "0", pos="center", size="footnotesize")
    a.caption, b.caption = "$f$ bounded on a thin set", "$f$ bounded on a wide set"
