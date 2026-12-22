"""N13, Chapter 8, fig:hhs-atoms. Three atoms on the line, on [0, 1], [2, 4] and [5, 9].

The program checks for each one that the integral is 0 and that the largest modulus is at most the inverse of the length.
"""

import math

from mhb.figlib import FULL, figure

ATOMS = [(0, 1, lambda x: 1.0 if x < 0.5 else -1.0), (2, 4, lambda x: (x - 3) / 2),
         (5, 9, lambda x: math.sin(math.pi * (x - 5) / 2) / 4)]
for a, b, f in ATOMS:
    v = [f(a + (b - a) * (i + 0.5) / 1000) for i in range(1000)]
    assert abs(sum(v)) < 1e-9 and max(map(abs, v)) <= 1 / (b - a) + 1e-12

ALT = ("Three graphs over disjoint intervals of the lengths 1, 2 and 4, each in a dashed rectangle. The longer the interval, the "
       "lower the rectangle. The first is a step from 1 to -1, the second a rising line and the third a wave.")


@figure("n13-hhs-atoms", size=(FULL * 0.95, 1.9), aspect="auto", alt=ALT)
def atoms(c):
    c.axes(-0.4, 9.6, -1.25, 1.1, xlabel="x", ylabel="", xticks=[], yticks=[-1, 1], origin=(0, 0), zero="", over=0.2)
    for a, b, f in ATOMS:
        h = 1 / (b - a)
        c.path([(a, -h), (b, -h), (b, h), (a, h), (a, -h)], color="muted", width=0.8, dash="dashed")
        for e in (a, b):
            c.label((e, -h), str(e), pos="below right" if e == 0 else "below", size="scriptsize", gap=3)
    c.path([(0, 0), (0, 1), (0.5, 1), (0.5, -1), (1, -1), (1, 0)], color="accent", width=1.4)
    c.path([(2, 0), (2, -0.5), (4, 0.5), (4, 0)], color="accent", width=1.4)
    c.path([(5 + i / 25, ATOMS[2][2](5 + i / 25)) for i in range(101)], color="accent", width=1.4)
