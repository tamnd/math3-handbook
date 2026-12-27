"""N15, Chapter 9, fig:ochr-relations. The relation (w, -z) of z and w, and two smooth functions with product 0."""

import numpy as np

from mhb.figlib import FULL, figure

GRID = [(i / 2, j / 2) for i in range(-2, 3) for j in range(-2, 3) if (i, j) != (0, 0)]


def relation(z, w):
    a, b = w, -z
    assert np.isclose(a * z + b * w, 0)
    return np.array([a, b])


X = np.linspace(-2, 2, 401)
PHI = np.array([np.exp(-1 / x) if x > 0 else 0.0 for x in X])
PSI = PHI[::-1]
assert np.allclose(PHI * PSI, 0) and np.isclose(PHI[-1], np.exp(-0.5))

ALT = ("Two panels. On the left, arrows at a grid of points around 0. Each arrow is at a right angle to the line from 0 "
       "to its point, and the arrows get longer away from 0. On the right, two curves over a line. One is 0 up to 0 "
       "and then rises, the other falls to 0 and stays 0 after it.")


@figure("n15-ochr-relations", size=(FULL, 2.3), panels=2, share=False, ratios=(1.0, 1.5), alt=ALT)
def draw(a, b):
    a.axes(-1.35, 1.35, -1.35, 1.35, xlabel="z", ylabel="w", xticks=[], yticks=[], over=0.15, zero="")
    for z, w in GRID:
        v = relation(z, w) * 0.36
        a.arrow((z - v[0] / 2, w - v[1] / 2), (z + v[0] / 2, w + v[1] / 2), color="accent", width=0.9)
    a.point((0, 0), color="ink", r=1.8)
    b.axes(-2, 2, 0, 0.8, xlabel="x", ylabel="", xticks=[], yticks=[], over=0.15, zero="")
    b.curve(np.column_stack([X, PHI]), color="accent", width=1.5)
    b.curve(np.column_stack([X, PSI]), color="ink", width=1.1, dash="dashed")
    b.label((1.3, float(np.exp(-1 / 1.3))), r"\varphi", pos="above left", gap=3)
    b.label((-1.3, float(np.exp(-1 / 1.3))), r"\psi", pos="above right", gap=3)
    b.label((0, 0), "0", pos="below", size="footnotesize", gap=3)
    a.caption = "one relation at all points"
    b.caption = "two functions with product 0"
