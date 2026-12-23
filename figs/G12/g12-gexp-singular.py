"""G12, Chapter 2, fig:gexp-singular.

(a) A plane through 0 in su(2) = R^3 with the circles of radius 2 pi and 4 pi. (b) The trace 2 cos(theta/2) of exp X
on a ray, theta = |a| from 0 to 4.6 pi.

The program sums the series of exp X for the matrices X = theta X_1 of su(2) and checks the trace and that exp X is -I at
2 pi and I at 4 pi. It also checks that det beta(ad X) = (2 sin(theta/2)/theta)^2 vanishes at both and not at pi, 3 pi.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

X1 = np.array([[1j / 2, 0], [0, -1j / 2]])


def expo(m):
    out, term = np.zeros((2, 2), complex), np.eye(2, dtype=complex)
    for k in range(1, 80):
        out += term
        term = term @ m / k
    return out


for th in (0.5, math.pi, 5.0, 2 * math.pi, 9.0, 4 * math.pi):
    assert abs(np.trace(expo(th * X1)) - 2 * math.cos(th / 2)) < 1e-9
assert np.allclose(expo(2 * math.pi * X1), -np.eye(2)) and np.allclose(expo(4 * math.pi * X1), np.eye(2))


def det(th):
    b = (1 - cmath.exp(-1j * th)) / (1j * th)
    return abs(b) ** 2


assert all(det(2 * k * math.pi) < 1e-20 and det((2 * k - 1) * math.pi) > 0.01 for k in (1, 2))
ALT = ("On the left two circles around the point 0 and a ray that crosses both. On the right a cosine curve that starts at 2, "
       "reaches -2 at 2 pi and 2 at 4 pi.")
U = 1.35


@figure("g12-gexp-singular", size=(FULL, 2.35), panels=2, ratios=(1.0, 1.45), share=False, alt=ALT)
def picture(l, r):
    ray = np.array([math.cos(math.radians(24)), math.sin(math.radians(24))])
    for k in (1, 2):
        l.circle((0, 0), 2 * k, color="accent", width=1.3)
    l.arrow((0, 0), 5.1 * ray, color="ink", width=0.8)
    l.point((0, 0), "0", pos="below left")
    for k in (1, 2):
        l.point(2 * k * ray, r=1.9)
    l.label((0, 2), "|X| = 2\\pi", pos="above", gap=3, size="footnotesize")
    l.label((0, 4), "|X| = 4\\pi", pos="above", gap=3, size="footnotesize")
    r.axes(0, 9.2, -2 * U, 2 * U, xlabel=r"\theta", ylabel="", xticks=[4, 8], xticklabels=[r"2\pi", r"4\pi"], yticks=[-2 * U, 2 * U],
           yticklabels=["-2", "2"], over=0.6, zero="", halo=True)
    r.curve([(2 * t / math.pi, 2 * U * math.cos(t / 2)) for t in np.linspace(0, 4.6 * math.pi, 200)])
    r.point((4, -2 * U), "-I", pos="below", r=1.9)
    r.point((8, 2 * U), "I", pos="above", r=1.9)
    r.label((0, 2 * U + 0.6), r"\operatorname{tr}\exp X", pos="above", gap=2, box=(1.2, 0.4))
    l.caption, r.caption = "", ""
