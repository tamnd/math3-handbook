"""N2, Chapter 4, fig:tot-jacobian-grid.

The polar map P(r, theta) = (r cos theta, r sin theta). (a) A grid of squares of side delta = 0.15 in the (r, theta)
plane, over [0.4, 1.6] x [0, 1.35], with the square [1, 1.15] x [0.6, 0.75] shaded. (b) The images of the grid
lines, which are circles and rays, the image of the shaded square, a piece of an annulus, and the dashed
parallelogram P(1, 0.6) + J_P(1, 0.6) [0, delta]^2.

The method: the program computes the area of the piece of the annulus, ((1.15^2 - 1)/2) delta = 0.0242, and the
area of the parallelogram, |det J_P| delta^2 = r delta^2 = 0.0225, as in the text. It checks that the corners of
the parallelogram are within 2 delta^2 of the images of the corners of the square.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

D = 0.15
R0, T0 = 1.0, 0.6
RS = 0.4 + D * np.arange(9)
TS = D * np.arange(10)
assert np.isclose(RS, R0).any() and np.isclose(TS, T0).any()


def P(r, t):
    return np.array([r * math.cos(t), r * math.sin(t)])


J = np.array([[math.cos(T0), -R0 * math.sin(T0)], [math.sin(T0), R0 * math.cos(T0)]])
PIECE = ((R0 + D) ** 2 - R0 ** 2) / 2 * D
PARA = abs(np.linalg.det(J)) * D * D
assert abs(PIECE - 0.0242) < 5e-5 and abs(PARA - 0.0225) < 1e-12
CORNERS = [(0, 0), (D, 0), (D, D), (0, D)]
PARAPTS = [P(R0, T0) + J @ np.array(v) for v in CORNERS]
for v, q in zip(CORNERS, PARAPTS):
    assert np.linalg.norm(P(R0 + v[0], T0 + v[1]) - q) < 2 * D * D
ALT = ("Two panels. On the left, a grid of small equal squares in the plane with axes r and theta, from r = 0.4 to "
       "1.6 and theta = 0 to 1.35, with the square at r = 1, theta = 0.6 shaded. On the right, the image in the x, y "
       "plane: arcs of circles and rays from the origin, which cut a part of a ring into curved cells. The shaded "
       "square goes to a shaded curved cell, and a dashed parallelogram on the same corner almost covers it.")


def piece(n=12):
    a = np.linspace(T0, T0 + D, n)
    return [P(R0, t) for t in a] + [P(R0 + D, t) for t in a[::-1]]


@figure("n2-jacobian-grid", size=(FULL, 2.5), panels=2, alt=ALT)
def grid(a, b):
    a.axes(0, 1.75, 0, 1.5, xlabel="r", ylabel=r"\theta", xticks=(0.4, 1, 1.6), yticks=(0.6, 1.35),
           yticklabels=("0.6", "1.35"))
    for r in RS:
        a.segment((r, TS[0]), (r, TS[-1]), color="muted", width=0.5)
    for t in TS:
        a.segment((RS[0], t), (RS[-1], t), color="muted", width=0.5)
    a.region([(R0, T0), (R0 + D, T0), (R0 + D, T0 + D), (R0, T0 + D)], k=0.4, edge="accent")
    a.caption = r"the $(r, \theta)$ plane"
    b.axes(0, 1.75, 0, 1.75, xticks=(1,), yticks=(1,))
    for r in RS:
        b.arc((0, 0), r, 0, math.degrees(TS[-1]), color="muted", width=0.5)
    for t in TS:
        b.segment(P(RS[0], t), P(RS[-1], t), color="muted", width=0.5)
    b.region(piece(), k=0.4, edge="accent")
    b.polygon(PARAPTS, color="ink", width=0.8, dash="dashed")
    b.point(P(R0, T0), r=1.3)
    b.label(P(R0, T0), r"\mathbf{P}(1, 0.6)", pos="below right", size="small", halo=True)
    b.caption = r"the image under $\mathbf{P}$"
