"""C8, Chapter 9, fig:hjac-generating. The canonical map (q, p) -> (q + p^2, p) that S = qP + P^3/3 generates.

A grid of squares of side 1/2 on -1 <= q, p <= 1 and its image. The program asserts that the map comes from S, and that
the image of the cell 0 <= q <= 1/2, 1/2 <= p <= 1 has the area 1/4.
"""

import numpy as np

from mhb.figlib import figure, style


def s(q, p):
    return q * p + p ** 3 / 3


H = 1e-5
for q, p in ((0.3, 0.7), (-0.8, -0.4)):
    assert abs((s(q + H, p) - s(q - H, p)) / (2 * H) - p) < 1e-9
    assert abs((s(q, p + H) - s(q, p - H)) / (2 * H) - (q + p * p)) < 1e-9


def phi(z):
    return float(z[0] + z[1] ** 2), float(z[1])


SIDE = np.linspace(0.5, 1, 40)
CELL = [(0.5, p) for p in SIDE] + [(0.0, p) for p in SIDE[::-1]]
FINE = np.linspace(0.5, 1, 4000)
X, Y = np.array([phi((0.5, p)) for p in FINE] + [phi((0.0, p)) for p in FINE[::-1]]).T
assert abs(0.5 * abs(np.dot(X, np.roll(Y, -1)) - np.dot(Y, np.roll(X, -1))) - 0.25) < 1e-6
MARKS = (-1, -0.5, 0, 0.5, 1)

ALT = ("Two panels. On the left a square grid about the origin with one shaded cell in its upper right part. On the "
       "right the image: the horizontal lines are shifted to the right, more so at the top and at the bottom, and the "
       "vertical lines are bent into parabolas that open to the right. The shaded cell is now a curved strip.")


@figure("c8-hjac-generating", size=(5.1, 2.3), panels=2, share=False, ratios=(1.0, 1.25), alt=ALT)
def generating(a, b):
    for c, f, x1, names in ((a, lambda z: z, 1.5, ("q", "p")), (b, phi, 2.5, ("Q", "P"))):
        c.region([f(z) for z in CELL], color="accent", k=0.6)
        c.axes(-1.3, x1, -1.3, 1.4, xlabel=names[0], ylabel=names[1], xticks=(), yticks=(), zero="")
        for m in MARKS:
            c.path([f((-1, m)), f((1, m))], color="ink", width=style.VECTOR)
            c.path([f((m, p)) for p in np.linspace(-1, 1, 81)], color="accent", width=style.VECTOR)
