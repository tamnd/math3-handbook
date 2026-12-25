"""G7, Chapter 3, fig:mrat-local. The function f = x/y = z/w on the cone xw = yz, with one formula on each of two open sets.

The program checks on all points of the cone over F_5 that the two formulas agree where both make sense.
"""

import itertools

import numpy as np

from mhb.figlib import figure, tint

P = 5
both = 0
for x, y, z, w in itertools.product(range(P), repeat=4):
    if (x * w - y * z) % P == 0 and y and w:
        assert x * pow(y, -1, P) % P == z * pow(w, -1, P) % P
        both += 1
assert both == (P - 1) * (P - 1) * P

ALT = ("A rectangle, the variety X, with two overlapping ovals. The left oval is D(y) with the formula f = x/y, the right one "
       "is D(w) with f = z/w. In the overlap stands x/y = z/w. In the rectangle outside both ovals stands "
       "y = w = 0, where f has no value.")


def oval(x0):
    return [(x0 + 1.55 * np.cos(s), 0.95 * np.sin(s)) for s in np.linspace(0, 2 * np.pi, 145)]


@figure("g7-mrat-local", size=(4.25, 2.3), alt=ALT)
def local(c):
    c.polygon([(-2.9, -1.65), (2.9, -1.65), (2.9, 1.45), (-2.9, 1.45)], color="ink", width=0.6)
    for x0, k in ((-0.95, 0.82), (0.95, 0.82)):
        c.polygon(oval(x0), fill=tint("accent", k), color="accent", width=0.8, opacity=0.75)
    c.curve(oval(-0.95), color="accent", width=0.8)
    c.label((-1.75, 0.95), "D(y)", pos="above", size="footnotesize", gap=0.5)
    c.label((1.75, 0.95), "D(w)", pos="above", size="footnotesize", gap=0.5)
    c.label((-1.6, 0), r"f = \dfrac{x}{y}", pos="center")
    c.label((1.6, 0), r"f = \dfrac{z}{w}", pos="center")
    c.label((0, 0), r"\dfrac{x}{y} = \dfrac{z}{w}", pos="center")
    c.label((-2.9, 1.45), "X", pos="below right", size="footnotesize", gap=3)
    c.label((0, -1.35), r"y = w = 0", pos="center", size="footnotesize")
