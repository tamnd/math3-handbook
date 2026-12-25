"""G6, Chapter 6, fig:rroc-cubic. The square torus and the real points of y^2 = x^3 - x.

(a) A fundamental square of the lattice Lambda = w (Z + iZ), with the two closed curves on which x and y are real:
Im z = 0 and Im z = w/2. (b) Their images under x = P(z), y = P'(z)/2 with P the Weierstrass function of Lambda. The
number w = 2.62205... is chosen such that P'^2 = 4 P^3 - 4 P. The program sums the lattice series, checks the equation
at some points, and checks that x and y are real on the two curves, with x >= 1 on the first and -1 <= x <= 0 on the
second.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

# w = 2 * the integral of dx/(2 sqrt(x^3 - x)) from 1 to infinity = Gamma(1/4)^2 / (2 sqrt(2 pi))
W = math.gamma(0.25) ** 2 / (2 * math.sqrt(2 * math.pi))


def wp(z):
    """P and P' for the lattice W(Z + iZ), by sums of 1/sin^2 over the rows. G_2 of the square lattice is pi."""
    z = z / W
    p, d = -math.pi + 0j, 0j
    for n in range(-7, 8):
        s = cmath.sin(math.pi * (z + 1j * n))
        p += math.pi ** 2 / s ** 2
        d -= 2 * math.pi ** 3 * cmath.cos(math.pi * (z + 1j * n)) / s ** 3
    return p / W ** 2, d / W ** 3


for z in (0.4 + 0.3j, 1.1 + 0.9j, 2.0 + 1.7j):
    p, d = wp(z)
    assert abs((d / 2) ** 2 - (p ** 3 - p)) < 1e-9
BRANCH = [wp(t * W) for t in np.linspace(0.02, 0.98, 400)]
OVAL = [wp(t * W + 0.5j * W) for t in np.linspace(0, 1, 121)]
for p, d in BRANCH:
    assert abs(p.imag) < 1e-7 * abs(p) and abs(d.imag) < 1e-7 * (1 + abs(d)) and p.real > 1 - 1e-9
for p, d in OVAL:
    assert abs(p.imag) < 1e-9 and abs(d.imag) < 1e-9 and -1 - 1e-9 < p.real < 1e-9
YMAX = 2.15
B = [(p.real, d.real / 2) for p, d in BRANCH if abs(d) / 2 < YMAX]
O = [(p.real, d.real / 2) for p, d in OVAL]

ALT = ("(a) A square. Its lower and upper sides are drawn as solid lines, with a dot p at the lower left corner, and a "
       "dashed line goes across it at half the height. (b) A plane curve with a dashed oval between x = -1 and x = 0 "
       "and a solid branch that starts at x = 1 and opens to the right.")


@figure("g6-rroc-cubic", size=(FULL * 0.95, 2.2), panels=2, share=False, alt=ALT)
def plot(a, b):
    sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
    a.region(sq, color="series1", k=0.92)
    a.segment((0, 0), (0, 1), color="muted", width=0.7)
    a.segment((1, 0), (1, 1), color="muted", width=0.7)
    a.segment((0, 0), (1, 0), color="series1", width=1.4)
    a.segment((0, 1), (1, 1), color="series1", width=1.4)
    a.segment((0, 0.5), (1, 0.5), color="series2", width=1.4, dash="dashed")
    for q in sq:
        a.point(q, r=2.0)
    a.label((0, 0), "p", pos="below left", size="footnotesize")
    b.axes(-1.2, 2.2, -2, 2, xlabel="x", ylabel="y", xticks=[-1, 1, 2], yticks=[-2, 2], over=0.3, zero="",
           bare=("x-1", "x1"))
    b.label((-1, 0), "-1", pos="below left", size="footnotesize", gap=3)
    b.label((1, 0), "1", pos="below left", size="footnotesize", gap=3)
    b.curve(B, color="series1", width=1.4)
    b.curve(O, color="series2", width=1.4, dash="dashed")
