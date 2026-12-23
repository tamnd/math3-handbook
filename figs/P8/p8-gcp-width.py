"""P8, Chapter 8, fig:gcp-width. The width of a convex set in the direction nu.

The set is bounded by the curve with the support function 1 + 0.1 cos(2p) + 0.06 sin(3p) + 0.04 cos(3p), which is convex
since h + h'' > 0. The program checks this and that the two dashed lines touch the set.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def h(p, order=0):
    if order == 0:
        return 1 + 0.1 * np.cos(2 * p) + 0.06 * np.sin(3 * p) + 0.04 * np.cos(3 * p)
    if order == 1:
        return -0.2 * np.sin(2 * p) + 0.18 * np.cos(3 * p) - 0.12 * np.sin(3 * p)
    return -0.4 * np.cos(2 * p) - 0.54 * np.sin(3 * p) - 0.36 * np.cos(3 * p)


def at(p):
    n, s = np.array([np.cos(p), np.sin(p)]), np.array([-np.sin(p), np.cos(p)])
    return h(p) * n + h(p, 1) * s


P = np.linspace(0, 2 * math.pi, 361)
assert np.all(h(P) + h(P, 2) > 0)
CURVE = [tuple(map(float, at(p))) for p in P]
A = math.radians(28)
U = np.array([math.cos(A), math.sin(A)])
W = np.array([-U[1], U[0]])
TOP, LOW = at(A), at(A + math.pi)
assert math.isclose(max(np.array(q) @ U for q in CURVE), TOP @ U, rel_tol=1e-3)
assert math.isclose(min(np.array(q) @ U for q in CURVE), LOW @ U, rel_tol=1e-3)
assert TOP @ U <= h(A) + 1e-12

ALT = ("A round convex region between two parallel dashed lines. The upper line touches it at a point t and the lower one "
       "at a point s. An arrow nu from the inside is orthogonal to the lines, and a double arrow between them is parallel "
       "to nu.")


@figure("p8-gcp-width", size=(0.7 * FULL, 2.2), alt=ALT)
def width(c):
    c.region(CURVE, color="accent")
    c.curve(CURVE, color="accent", width=1.1)
    for p in (TOP, LOW):
        m = (p @ U) * U
        c.segment(tuple(m - 1.45 * W), tuple(m + 1.45 * W), color="ink", width=0.8, dash="dashed")
    side = -1.3 * W
    c.arrow(tuple(side), tuple((TOP @ U) * U + side), color="muted", width=0.8)
    c.arrow(tuple(side), tuple((LOW @ U) * U + side), color="muted", width=0.8)
    c.arrow((0, 0), tuple(0.6 * U), color="ink", width=1.1)
    c.label(tuple(0.6 * U), r"\nu", pos="right")
    c.point(tuple(TOP), "t", pos="right", color="ink", r=2.0)
    c.point(tuple(LOW), "s", pos="left", color="ink", r=2.0)
