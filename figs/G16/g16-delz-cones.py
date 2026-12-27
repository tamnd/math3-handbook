"""G16, Chapter 7, fig:delz-cones. Three local cones for an effective action of T^2 on a manifold of dimension 4.

The program asserts that the weights, with a primitive vector on the line in the second panel, are a basis of the
integer lattice. It also asserts that random points of each cone fall into the region that is drawn.
"""

import math

import numpy as np

from mhb.figlib import figure, style

W1, W2 = np.array([1, 0]), np.array([-1, 1])      # the weights at the fixed point
LINE, V1 = np.array([2, 1]), np.array([-1, 0])    # the annihilator of the circle and the weight of the circle
R = 1.75
det = lambda u, v: int(u[0] * v[1] - u[1] * v[0])
deg = lambda v: math.degrees(math.atan2(v[1], v[0]))
assert abs(det(W1, W2)) == 1 and abs(det(LINE, V1)) == 1
FIX = (deg(W1), deg(W2))
HALF = (deg(LINE), deg(LINE) + 180)
assert 0 < FIX[1] - FIX[0] < 180
rng = np.random.default_rng(3)
for s, t in rng.random((500, 2)):
    assert FIX[0] <= deg(s * W1 + t * W2) <= FIX[1]
    a = deg((2 * s - 1) * LINE + t * V1) % 360
    assert HALF[0] - 1e-9 <= a <= HALF[1] + 1e-9


def sector(a, b):
    w = np.radians(np.linspace(a, b, 90))
    return np.concatenate([[(0.0, 0.0)], R * np.stack([np.cos(w), np.sin(w)], axis=-1)])


ALT = ("Three panels. In the first a shaded sector with two blue sides and a black dot at its corner, and two orange "
       "arrows from the dot along the sides, with the labels w 1 and w 2. In the second a shaded half disc on one side "
       "of a slanted blue line, and one orange arrow from the dot on the line into it. In the third a shaded disc "
       "with the dot in the middle.")


@figure("g16-delz-cones", size=(5.2, 1.9), panels=3, alt=ALT)
def draw(a, b, c):
    a.region(sector(*FIX), color="series1", k=0.82)
    b.region(sector(*HALF)[1:], color="series1", k=0.82)
    c.region(sector(0, 360)[1:], color="series1", k=0.82)
    for v in (W1, W2):
        a.segment((0, 0), R * v / np.linalg.norm(v), color="series1", width=1.4)
    u = R * LINE / np.linalg.norm(LINE)
    b.segment(-u, u, color="series1", width=1.4)
    b.label(u, r"\mathfrak{h}^\circ", pos="below", size="footnotesize", color="series1")
    a.arrow((0, 0), W1, color="series2", width=1.4)
    a.label((0.6, 0), "w_1", pos="below", size="footnotesize", color="series2")
    a.arrow((0, 0), W2, color="series2", width=1.4)
    a.label((-0.62, 0.62), "w_2", pos="below left", size="footnotesize", color="series2")
    b.arrow((0, 0), V1, color="series2", width=1.4)
    b.label(V1, "w_1", pos="above", size="footnotesize", color="series2")
    for p in (a, b, c):
        p.point((0, 0), color="ink", r=2.2)
        p.view(-1.8, 1.85, -1.8, 1.8)
    a.label((0, 0), r"\mu(x)", pos="below", size="footnotesize")
    b.label((0, 0), r"\mu(x)", pos="below right", size="footnotesize")
    c.label((0, 0), r"\mu(x)", pos="below", size="footnotesize")
    a.caption = "a fixed point"
    b.caption = "a circle"
    c.caption = "a free orbit"
