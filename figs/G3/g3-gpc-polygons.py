"""G3, Chapter 2, fig:gpc-polygons.

Left: the regular n-gons with n = 3, 4, 6, 12 inscribed in unit circles. Right: the isoperimetric ratio
Q_n = pi/(n tan(pi/n)) of eq:gpc-polygon-ratio for 3 <= n <= 24, with the line Q = 1 of the circle.

The method: for each n the program builds the vertices, computes the length and the signed area by the shoelace
formula (g3kit.poly_length and g3kit.poly_area), and checks that 4 pi A/L^2 equals the formula. It checks the four
marked values 0.605, 0.785, 0.907 and 0.977.
"""

import math

import numpy as np

from g3kit import poly_area, poly_length
from mhb.figlib import FULL, figure


def ngon(n, c=(0.0, 0.0)):
    return [np.array([c[0] + math.cos(math.pi / 2 + 2 * math.pi * k / n), c[1] + math.sin(math.pi / 2 + 2 * math.pi * k / n)])
            for k in range(n)]


def q_formula(n):
    return math.pi / (n * math.tan(math.pi / n))


NS = list(range(3, 25))
for n in NS:
    pts = ngon(n)
    q = 4 * math.pi * poly_area(pts) / poly_length(pts) ** 2
    assert abs(q - q_formula(n)) < 1e-12
SHOWN = (3, 4, 6, 12)
assert [round(q_formula(n), 3) for n in SHOWN] == [0.605, 0.785, 0.907, 0.977]
SX, SY = 0.14, 2.2     # page units per unit of n and of Q
CENTRES = ((0, 1.15), (2.4, 1.15), (0, -1.15), (2.4, -1.15))
ALT = ("Two panels. Left: four regular polygons inside unit circles, a triangle, a square, a hexagon and a "
       "twelve-gon. Right: dots of the ratio Q against n from 3 to 24, rising from about 0.6 towards a dashed "
       "line at 1; four dots are larger.")


@figure("g3-gpc-polygons", size=(FULL, 2.6), panels=2, share=False, ratios=(1, 1.35), alt=ALT)
def polygons(a, b):
    for n, c in zip(SHOWN, CENTRES):
        a.circle(c, 1.0, color="muted", width=0.5)
        a.path(ngon(n, c), color="ink", width=1.0, closed=True)
        a.label((c[0], c[1]), rf"n = {n}", pos="center", size="footnotesize")
    b.axes(0, 25 * SX, 0, 1.0 * SY, xlabel="n", ylabel="Q_n", xticks=[3 * SX, 6 * SX, 12 * SX, 24 * SX],
           xticklabels=["3", "6", "12", "24"], yticks=[0.5 * SY, SY], yticklabels=[r"\tfrac12", "1"])
    b.segment((0, SY), (25 * SX, SY), color="muted", width=0.6, dash="dashed")
    for n in NS:
        big = n in SHOWN
        b.point((n * SX, q_formula(n) * SY), r=1.4 if big else 0.8, color="accent" if big else "ink")
    for n, pos in ((3, "right"), (4, "below right"), (6, "below right"), (12, "below")):
        b.label((n * SX, q_formula(n) * SY), f"{q_formula(n):.3f}", pos=pos, size="footnotesize")
