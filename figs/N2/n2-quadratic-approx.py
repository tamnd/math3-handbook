"""N2, Chapter 6, fig:hder-quadratic-approx.

The graph of f(x, y) = e^x cos y over |x|, |y| <= 1 as a mesh of patches, and the graph of its Taylor polynomial of
order two at the origin, T2 = 1 + x + (x^2 - y^2)/2, as a dashed grid.

The method: the program checks that f - T2 is small near the origin, below 0.002 at (0.1, 0.2), as in the example
of the chapter, and that the gap grows towards the corners of the square, where it is above 0.1.
"""

import math

import numpy as np

from mhb.figlib import figure

f = lambda x, y: math.exp(x) * math.cos(y)
T2 = lambda x, y: 1 + x + 0.5 * (x * x - y * y)
assert abs(f(0.1, 0.2) - 1.083141) < 1e-6 and abs(f(0.1, 0.2) - T2(0.1, 0.2)) < 0.002
assert abs(f(1, 1) - T2(1, 1)) > 0.1 and abs(f(-1, 1) - T2(-1, 1)) > 0.1

ALT = ("A curved surface over a square, the graph of e^x cos y, which rises steeply towards the side x = 1 and "
       "bends down towards the sides y = 1 and y = -1. A dashed grid, the graph of the Taylor polynomial, lies on "
       "the surface near the centre and separates from it near the corners.")

N = 10


@figure("n2-quadratic-approx", size=(3.4, 2.7), view=(-68, 18), alt=ALT)
def quadratic_approx(c):
    c.axes3((1.6, 1.6, 3.2))
    g = np.linspace(-1, 1, N + 1)
    for i in range(N):
        for j in range(N):
            quad = [(g[i], g[j]), (g[i + 1], g[j]), (g[i + 1], g[j + 1]), (g[i], g[j + 1])]
            c.polygon3([(x, y, f(x, y)) for x, y in quad], fill="accent", k=0.55, opacity=0.85, edge=None)
    for i in range(N + 1):
        for j in range(N):
            for p, q in (((g[i], g[j]), (g[i], g[j + 1])), ((g[j], g[i]), (g[j + 1], g[i]))):
                c.segment3((*p, f(*p)), (*q, f(*q)), color="muted", width=0.3)
                if i % 2 == 0:
                    c.segment3((*p, T2(*p) + 0.002), (*q, T2(*q) + 0.002), color="ink", width=0.6, dash="dashed")
    c.point((0, 0, 1))
