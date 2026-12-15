"""A3, Chapter 6, fig:alt-conjugate-relabel. Conjugation as a relabelling of the arrow picture.

tau = (1 2 3)(4 5) and sigma = (1 4)(2 5) in S_5. The left panel draws tau as two loops. The right panel draws the
same loops with each label i replaced by sigma(i). The program computes sigma tau sigma^{-1} as a product of
permutations and checks that it is the permutation of the right panel, (4 5 3)(1 2).
"""

import math

from mhb.figlib import FULL, figure

N = 5


def perm(cycles):
    p = {i: i for i in range(1, N + 1)}
    for c in cycles:
        for k, x in enumerate(c):
            p[x] = c[(k + 1) % len(c)]
    return p


def mul(p, q):
    return {i: p[q[i]] for i in q}


def inv(p):
    return {y: x for x, y in p.items()}


TAU_CYC = [[1, 2, 3], [4, 5]]
TAU, SIGMA = perm(TAU_CYC), perm([[1, 4], [2, 5]])
CONJ = mul(mul(SIGMA, TAU), inv(SIGMA))
NEW_CYC = [[SIGMA[x] for x in c] for c in TAU_CYC]
assert CONJ == perm(NEW_CYC) and NEW_CYC == [[4, 5, 3], [1, 2]]

ALT = ("Two copies of the same picture: a triangle of curved arrows and a pair of curved arrows. In the left copy "
       "the triangle carries the labels 1, 2, 3 and the pair 4, 5. In the right copy each label i is replaced by "
       "sigma(i): the triangle carries 4, 5, 3 and the pair 1, 2. The right copy is sigma tau sigma inverse.")


def bent(c, p, q, colour, bend):
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    ctrl = (mx + bend * dy, my - bend * dx)
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * ctrl[0] + t * t * q[0],
            (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * ctrl[1] + t * t * q[1]) for t in
           [0.12 + 0.76 * i / 30 for i in range(31)]]
    c.path(pts, color=colour, width=0.8, arrow="->")


def loops(c, cycles):
    spots = []
    for j in range(3):
        t = math.radians(90 - 120 * j)
        spots.append((0.7 * math.cos(t), 0.7 * math.sin(t)))
    spots += [(1.6, 0.0), (2.6, 0.0)]
    cols = ["series1"] * 3 + ["series2"] * 2
    labels = cycles[0] + cycles[1]
    for k in range(3):
        bent(c, spots[k], spots[(k + 1) % 3], "series1", 0.15)
    bent(c, spots[3], spots[4], "series2", 0.3)
    bent(c, spots[4], spots[3], "series2", 0.3)
    where = ["above", "right", "left", "left", "right"]
    for p, lab, col, w in zip(spots, labels, cols, where):
        c.point(p, color=col)
        c.label(p, str(lab), pos=w, size="footnotesize")


@figure("a3-alt-conjugate-relabel", size=(FULL * 0.85, 1.6), panels=2, alt=ALT)
def relabel(a, b):
    loops(a, TAU_CYC)
    a.caption = r"$\tau = (1\,2\,3)(4\,5)$"
    loops(b, NEW_CYC)
    b.caption = r"$\sigma\tau\sigma^{-1} = (4\,5\,3)(1\,2)$"
