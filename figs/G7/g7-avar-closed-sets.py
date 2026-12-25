"""G7, Chapter 1, fig:avar-closed-sets. Closed sets of the line and of the plane, and a set that is not closed.

Left: the zeros of (x + 2)(x + 1/2)(x - 1)(x - 2). Middle: the union of the parabola y = x^2 - 1, the line x + 2y = 2
and two points. Right: the disk x^2 + y^2 < 1. The program finds the roots, checks that the two points lie on neither
curve, and that a cubic polynomial that vanishes at the points of a grid inside the disk is 0 (a rank computation).
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure, tint

ROOTS = [-2.0, -0.5, 1.0, 2.0]
assert np.allclose(sorted(np.roots(np.poly(ROOTS))), ROOTS)
PAR = lambda x: x * x - 1
LIN = lambda x: 1 - x / 2
PTS = [(-1.5, -0.7), (1.2, -0.6)]
for x, y in PTS:
    assert abs(y - PAR(x)) > 0.3 and abs(y - LIN(x)) > 0.3
GRID = [(a / 4, b / 4) for a, b in itertools.product(range(-3, 4), repeat=2) if a * a + b * b < 16]
MONO = [(i, j) for i in range(4) for j in range(4 - i)]
assert np.linalg.matrix_rank(np.array([[x ** i * y ** j for i, j in MONO] for x, y in GRID])) == len(MONO) == 10

ALT = ("Three panels. Left: a horizontal line with four dots, a closed set of the line. Middle: a parabola that opens "
       "upward, a sloping line that crosses it twice, and two single points, together a closed set of the plane. Right: a "
       "shaded disk with a dashed boundary in the plane, with the words: not closed.")


@figure("g7-avar-closed-sets", size=(FULL, 1.75), panels=3, alt=ALT)
def closed(a, b, c):
    a.segment((-2.8, 0), (2.8, 0), color="muted", width=0.6)
    a.points([(r, 0) for r in ROOTS], color="accent")
    a.label((2.8, 0), r"\mathbb{A}^1", pos="above", size="footnotesize")
    for p in (b, c):
        p.segment((-2.3, 0), (2.3, 0), color="light", width=0.5)
        p.segment((0, -1.7), (0, 2.6), color="light", width=0.5)
    xs = [-1.85 + 3.7 * i / 80 for i in range(81)]
    b.curve([(x, PAR(x)) for x in xs], color="accent")
    b.curve([(-2.3, LIN(-2.3)), (2.3, LIN(2.3))], color="accent")
    b.points(PTS, color="accent")
    c.region([(np.cos(s), np.sin(s)) for s in np.linspace(0, 2 * np.pi, 121)], color="accent", k=0.7)
    c.circle((0, 0), 1.0, color=tint("accent", 0.4), width=0.7, dash="dashed")
    a.caption, b.caption, c.caption = "closed", "closed", "not closed"
