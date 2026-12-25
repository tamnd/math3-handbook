"""G8, Chapter 8, fig:chad-centre.

(a) Five points of the hyperbolic plane (at the distances and angles of PTS), the smallest ball that contains them, its
centre c, and the first 40 steps of the farthest point rule from the first point. (b) The distance d(c_i, c) for i = 1
to 1000 and the bound r/sqrt(i), both on logarithmic scales.

The exact centre is the best of the points that two or three points of the set fix: the middle of two points, or the
point with equal distances from three points. The program checks that the
ball contains the set, that the rule stays below the bound, and prints c, r and some distances.
"""

import itertools
import math

import numpy as np

from g8chadkit import Disc, along, at, ball, dist
from g8rcurkit import Plot
from mhb.figlib import FULL, figure

PTS = [at(1.9, 200), at(1.7, 95), at(1.8, 318), at(0.8, 20), at(1.0, 250)]


def sheet(z):
    s = abs(z) ** 2
    return np.array([2 * z.real, 2 * z.imag, 1 + s]) / (1 - s)


def back(x):
    s = x[0] ** 2 + x[1] ** 2 - x[2] ** 2
    if s >= 0:
        return None
    x = x / math.copysign(math.sqrt(-s), x[2])
    return complex(x[0], x[1]) / (1 + x[2])


def far(z):
    return max(PTS, key=lambda a: dist(z, a))


CAND = [along(p, q, 0.5) for p, q in itertools.combinations(PTS, 2)]
for p, q, s in itertools.combinations(PTS, 3):
    n = np.cross(sheet(p) - sheet(q), sheet(p) - sheet(s))
    z = back(np.array([n[0], n[1], -n[2]]))
    if z is not None:
        assert abs(dist(z, p) - dist(z, q)) < 1e-9 and abs(dist(z, p) - dist(z, s)) < 1e-9
        CAND.append(z)
CEN = min(CAND, key=lambda z: dist(z, far(z)))
RAD = dist(CEN, far(CEN))
ON = [i for i, p in enumerate(PTS) if abs(dist(CEN, p) - RAD) < 1e-9]
WALK = [PTS[0]]
for i in range(1, 1000):
    WALK.append(along(WALK[-1], far(WALK[-1]), 1 / (i + 1)))
GAP = [dist(z, CEN) for z in WALK]
assert all(g <= RAD / math.sqrt(i + 1) + 1e-9 for i, g in enumerate(GAP))
print("centre", round(CEN.real, 5), round(CEN.imag, 5), "r", round(RAD, 5), "points on the ball", ON)
print("d(c_i, c) for i = 1, 2, 10, 100, 1000", [round(GAP[i - 1], 5) for i in (1, 2, 10, 100, 1000)])
ALT = ("On the left a disc with five points. A circle passes through three of them and contains the others. A path "
       "that turns often leads from one point to the centre of the circle. On the right a curve that falls with many "
       "small jags up and down, below a straight dashed falling line.")


@figure("g8-chad-centre", size=(FULL, 2.45), panels=2, ratios=(1.0, 1.2), share=False, alt=ALT)
def picture(a, b):
    d = Disc(a)
    d.path(ball(CEN, RAD), closed=True, color="series3", width=1.0)
    for z, w in zip(WALK[:40], WALK[1:41]):
        d.seg(z, w, color="series1", width=0.6)
    for p in PTS:
        d.dot(p, r=1.7)
    d.dot(CEN, r=1.7)
    d.label(CEN, "c", pos="below right", gap=5)
    d.label(PTS[0], "c_1", pos="left")
    p = Plot(b, (0, 3), (-3.3, 0.6), xlabel="i", ylabel="d(c_i, c)", xticks=[(0, "1"), (1, "10"), (2, "10^2"), (3, "10^3")],
             yticks=[(-3, "10^{-3}"), (-2, "10^{-2}"), (-1, "10^{-1}"), (0, "1")], W=3.0, H=2.2, origin=(0, -3.3))
    keep = sorted({round(10 ** (k / 60)) for k in range(181)})
    p.path([(math.log10(i), math.log10(GAP[i - 1])) for i in keep], color="series1", width=0.9)
    p.path([(0, math.log10(RAD)), (3, math.log10(RAD) - 1.5)], color="ink", width=1.0, dash="dashed")
    p.label((1.9, math.log10(RAD) - 0.95), r"r/\sqrt{i}", pos="above right")
