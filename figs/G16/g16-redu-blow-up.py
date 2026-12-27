"""G16, Chapter 6, fig:redu-blow-up. The image of CP^2 for the torus T^2, and the image of its blow-up of size a.

The corner mu_1 + mu_2 < a is the image of a ball with pi r^2 = a. The program asserts that the areas of the triangle
and of the corner are the volumes pi^2/2 and a^2/2 of CP^2 and of the ball, and it finds the lengths of the edges.
"""

import math

import numpy as np

from mhb.figlib import figure, style

A = 0.36 * math.pi
TRI = np.array([(0, 0), (math.pi, 0), (0, math.pi)])
CUT = np.array([(A, 0), (math.pi, 0), (0, math.pi), (0, A)])


def area(p):
    q = np.roll(p, -1, axis=0)
    return abs((p[:, 0] * q[:, 1] - p[:, 1] * q[:, 0]).sum()) / 2


r = math.sqrt(A / math.pi)
assert math.isclose(area(TRI), math.pi**2 / 2)
assert math.isclose(area(TRI) - area(CUT), math.pi**2 * r**4 / 2)
lattice = lambda v: np.abs(v).max()      # the edges have the directions (1, 0), (0, 1) and (1, -1)
edges = [lattice(e) for e in np.roll(CUT, -1, axis=0) - CUT]
assert np.allclose(edges, [math.pi - A, math.pi, math.pi - A, A])

ALT = ("Two panels. On the left a right triangle with a small shaded triangle in the corner at the origin. On the right "
       "the same triangle without this corner. The new slanted edge is orange and has the label a, the two edges on the axes "
       "have the label pi minus a, and the long edge has the label pi.")


@figure("g16-redu-blow-up", size=(5.0, 2.4), panels=2, alt=ALT)
def draw(a, b):
    for p in (a, b):
        p.path([(0, 0), (3.75, 0)], color="muted", width=style.CTRL, arrow="->")
        p.path([(0, 0), (0, 3.75)], color="muted", width=style.CTRL, arrow="->")
        p.label((3.75, 0), r"\mu_1", pos="below", size="footnotesize")
        p.label((0, 3.75), r"\mu_2", pos="right", size="footnotesize")
        p.view(-0.9, 4.1, -0.75, 4.0)
    a.region(TRI, color="series1", k=0.85)
    a.region([(0, 0), (A, 0), (0, A)], color="series2", k=0.55)
    a.path(TRI, color="series1", width=1.3, closed=True)
    a.path([(A, 0), (0, A)], color="series2", width=1.1, dash="dashed")
    a.label((A, 0), "a", pos="below", size="footnotesize")
    a.label((0, A), "a", pos="left", size="footnotesize")
    a.label((math.pi, 0), r"\pi", pos="below", size="footnotesize")
    a.label((0, math.pi), r"\pi", pos="left", size="footnotesize")
    b.region(CUT, color="series1", k=0.85)
    b.path(CUT, color="series1", width=1.3)
    b.path([(0, math.pi), (0, A)], color="series1", width=1.3)
    b.path([(A, 0), (0, A)], color="series2", width=2.0)
    for q in CUT:
        b.point(q, color="ink", r=1.7)
    b.label((A / 2, A / 2), "a", pos="below left", color="series2", size="footnotesize")
    b.label(((A + math.pi) / 2, 0), r"\pi - a", pos="below", size="footnotesize")
    b.label((0, (A + math.pi) / 2), r"\pi - a", pos="left", size="footnotesize")
    b.label((math.pi / 2, math.pi / 2), r"\pi", pos="above right", size="footnotesize")
    a.caption = r"$\mathbb{C}P^2$"
    b.caption = "the blow-up"
