"""G11, Chapter 2, fig:swhc-collar. A manifold W with boundary M, a collar, and the sets of the proof of Pontryagin's theorem.

W is the region inside the curve M: theta -> (1.6 r(theta) cos(theta), r(theta) sin(theta)) with r(theta) = 1 + 0.15 cos(3 theta).
The collar is kappa(x, t) = (1 - t / 2) x for x on M and 0 <= t < 1. The strip N_- = kappa_(0, 1/4) lies between M and the level
t = 1/4, the compact set A is the rest of W, and the band C = kappa_[1/4, 3/4] lies in A. The dashed curve is e_(1/8)(M), the level
t = 1/8, and q = kappa(x, 1/2) lies in C. The program checks that r > 0, that the levels are nested, and that q lies in C.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TAU = 2 * math.pi
TH = np.linspace(0, TAU, 241)


def r(th):
    return 1 + 0.15 * math.cos(3 * th)


def m(th):
    return np.array([1.6 * r(th) * math.cos(th), r(th) * math.sin(th)])


def kappa(th, t):
    return (1 - t / 2) * m(th)


def level(t):
    return [kappa(th, t) for th in TH]


assert min(r(th) for th in TH) > 0.8
for th in TH:
    for t0, t1 in ((0, 1 / 8), (1 / 8, 1 / 4), (1 / 4, 1 / 2), (1 / 2, 3 / 4)):
        assert np.linalg.norm(kappa(th, t1)) < np.linalg.norm(kappa(th, t0))
THQ = 0.62 * math.pi
Q = kappa(THQ, 1 / 2)
assert np.linalg.norm(kappa(THQ, 3 / 4)) < np.linalg.norm(Q) < np.linalg.norm(kappa(THQ, 1 / 4))   # q lies in C
TN, TE = -0.12 * math.pi, 0.2 * math.pi                         # where the labels of N_- and e_(1/8)(M) point to

ALT = ("An oval region with three slight bulges, bounded by the curve M. Along M runs a thin strip N_- in one colour. Inside the "
       "strip a dashed curve, e_{1/8}(M), runs parallel to M. Everything inside the strip is the set A, in a second colour. The "
       "outer part of A is a band C of the collar, next to the strip N_- and parallel to M, in a third colour. A point q lies in "
       "the middle of the band.")


@figure("g11-swhc-collar", size=(FULL, 2.3), alt=ALT)
def collar(a):
    a.region(level(0) + level(1 / 4)[::-1], color="series2")
    a.region(level(1 / 4), color="series1")
    a.region(level(1 / 4) + level(3 / 4)[::-1], color="series3", k=0.7)
    a.path(level(0), color="ink", width=1.2, closed=True)
    a.path(level(1 / 4), color="muted", width=0.6, closed=True)
    a.path(level(3 / 4), color="muted", width=0.6, closed=True)
    a.path(level(1 / 8), color="series2", width=0.8, dash="dashed", closed=True)
    a.point(Q, color="ink")
    a.label(Q, "q", pos="right", gap=3)
    a.label(kappa(0.75 * math.pi, 0), "M", pos="above left", gap=3)
    a.label((0, 0), "A", pos="center", color="series1")
    a.label(kappa(1.25 * math.pi, 1 / 2), "C", pos="center", color="series3")
    p = kappa(TN, 1 / 8)
    a.segment(p, p + np.array([0.75, -0.3]), color="muted", width=0.5)
    a.label(p + np.array([0.75, -0.3]), "N_-", pos="right", color="series2", gap=2)
    p = kappa(TE, 1 / 8)
    a.segment(p, p + np.array([0.7, 0.35]), color="muted", width=0.5)
    a.label(p + np.array([0.7, 0.35]), "e_{1/8}(M)", pos="right", color="series2", gap=2)
