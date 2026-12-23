"""N20, Chapter 4, fig:rcfb-corner. A square of level k with two later stages, a line and the strip around it.

The square has the side 1. The strip has the half width 1/2 around a line through the center. The program checks for many lines
that one of the four corners has a distance of at least 1/2 from the line.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

CORNERS = np.array([(0, 0), (1, 0), (0, 1), (1, 1)], float)
rng = np.random.default_rng(0)
for _ in range(20000):
    a, d = rng.uniform(0, math.pi), rng.uniform(-1.5, 1.5)
    assert max(abs(CORNERS @ np.array([math.cos(a), math.sin(a)]) - d)) >= 0.5 - 1e-12
ANGLE = math.radians(24)
E = np.array([math.cos(ANGLE), math.sin(ANGLE)])
N = np.array([-E[1], E[0]])
M = np.array([0.5, 0.5])
OUT = [p for p in CORNERS if abs((p - M) @ N) > 0.5]
assert len(OUT) == 2


def corners(k):
    c = [0.0]
    for _ in range(k):
        c = [a / 4 for a in c] + [(a + 3) / 4 for a in c]
    return [(a, b) for a in c for b in c]


ALT = ("A square with sixteen tiny squares near its four corners. A slanted line goes through the center of the square, with a "
       "shaded strip around it whose width is the side of the square. Two opposite corners of the square stick out of the "
       "strip and are marked with dots.")


@figure("n20-rcfb-corner", size=(FULL * 0.6, 2.4), alt=ALT)
def draw(c):
    h = 0.95
    c.region([M - h * E - N / 2, M + h * E - N / 2, M + h * E + N / 2, M - h * E + N / 2], color="muted", k=0.86)
    for s in (-0.5, 0.5):
        c.segment(M - h * E + s * N, M + h * E + s * N, color="muted", width=0.5, dash="dashed")
    c.segment(M - h * E, M + h * E, color="ink", width=1.0)
    c.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.6, closed=True)
    for x, y in corners(1):
        c.path([(x, y), (x + 0.25, y), (x + 0.25, y + 0.25), (x, y + 0.25)], color="accent", width=0.6, closed=True)
    for x, y in corners(2):
        c.region([(x, y), (x + 1 / 16, y), (x + 1 / 16, y + 1 / 16), (x, y + 1 / 16)], color="accent", k=0.3)
    for p in OUT:
        c.point(p, r=2.4)
    a = M - 0.86 * h * E
    c.arrow(a, a + N / 2, both=True, width=0.6)
    c.label(a + 0.27 * N, r"\frac12 4^{-k}", pos="right", gap=3)
    c.label(M + h * E, r"\Lambda", pos="right", gap=3)
