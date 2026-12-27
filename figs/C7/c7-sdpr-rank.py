"""C7, Chapter 11, fig:sdpr-rank. A segment of optimal solutions with a corner of rank 1, and the bound on the rank.

The program checks that all points of the segment x_12 = -1 are feasible, that the middle has rank 2 and the end rank 1, and
that the largest r with r(r+1)/2 <= n is below sqrt(2n)."""

import math

import numpy as np
from mhb.figlib import WIDE, figure
from mhb.figlib.space import Camera

CAM = Camera(128, 20)
END, OTHER = (-1, 1, -1), (-1, -1, 1)
CORNERS = [(1, 1, 1), (1, -1, -1), END, OTHER]


def eig(p):
    x, y, z = p
    return np.linalg.eigvalsh([[1, x, y], [x, 1, z], [y, z, 1]])


for t in np.linspace(-1, 1, 21):
    assert eig((-1, t, -t))[0] > -1e-12
assert sum(eig((-1, 0, 0)) > 1e-9) == 2 and sum(eig(END) > 1e-9) == 1


def outward(p):
    x, y, z = p
    return np.array([x - y * z, y - x * z, z - x * y])


def flat(p):
    return tuple(CAM.project(np.array(p, float)))


def hull(pts):
    pts = sorted(set((round(x, 6), round(y, 6)) for x, y in pts))

    def half(seq):
        out = []
        for p in seq:
            while len(out) > 1 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                    - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])


SURFACE = [(math.cos(a), math.cos(b), math.cos(a - b)) for a in np.linspace(0, math.pi, 61)
           for b in np.linspace(0, 2 * math.pi, 121)]
NMAX = 60
UP = 4.6        # one unit of the rank in panel (b), in units of n
HIDDEN = (1, -1, -1)


def rank(n):
    return max(r for r in range(1, n + 1) if r * (r + 1) // 2 <= n)


assert all(rank(n) < math.sqrt(2 * n) for n in range(1, 2000)) and rank(100) == 13 and rank(5) == 2
JUMPS = [r * (r + 1) // 2 for r in range(1, 12) if r * (r + 1) // 2 <= NMAX]
assert rank(NMAX) == 10

assert min(CORNERS, key=lambda p: np.array(p) @ CAM.eye) == HIDDEN

ALT = ("Two panels. (a) The rounded body inside a thin cube, with three marked corners in front. One segment between two corners is "
       "thick. A point X is in its middle, and an arrow goes from X along the segment to a corner. (b) A plot for n from 1 "
       "to 60. The solid steps go up by 1 at n = 1, 3, 6, 10, 15, 21, 28, 36, 45 and 55 and end at 10. The dashed curve, "
       "the square root of 2n, is above the steps and ends near 11.")
assert JUMPS == [1, 3, 6, 10, 15, 21, 28, 36, 45, 55] and round(math.sqrt(2 * NMAX)) == 11


@figure("c7-sdpr-rank", size=(WIDE, 2.4), panels=2, share=False, alt=ALT)
def low_rank(a, b):
    cube = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    for p in cube:
        for q in cube:
            if p < q and sum(s != t for s, t in zip(p, q)) == 1:
                a.segment(flat(p), flat(q), color="light", width=0.6)
    a.polygon(hull([flat(p) for p in SURFACE]), fill="series1!14", color="muted", width=0.8)
    for i in range(4):
        for j in range(i):
            p, q = np.array(CORNERS[i], float), np.array(CORNERS[j], float)
            if outward((p + q) / 2) @ CAM.eye > 0:
                a.segment(flat(p), flat(q), color="ink", width=0.7)
    a.segment(flat(OTHER), flat(END), color="series2", width=2.4)
    m = (-1, 0, 0)
    d = np.array(flat(END)) - np.array(flat(OTHER))
    n = np.array([-d[1], d[0]]) / np.hypot(*d)
    n = n if n[1] > 0 else -n
    s = 0.16 * n
    a.arrow(tuple(np.array(flat(m)) + s), tuple(np.array(flat((-1, 0.85, -0.85))) + s), color="ink", width=1.0)
    for p in CORNERS:
        if p != HIDDEN:
            a.point(flat(p), color="ink", r=2.0)
    a.point(flat(m), "X", pos="right", color="ink", r=2.4, gap=5)
    b.view(-6, 70, -8, 60)
    b.axes(0, NMAX, 0, 11 * UP, xlabel="n", ylabel="", xticks=[20, 40, 60], yticks=[5 * UP, 10 * UP],
           yticklabels=["5", "10"], over=0.0)
    b.function(lambda x: UP * math.sqrt(2 * x), 0, NMAX, color="series2", width=1.1, dash="dashed")
    pts = []
    for r, x in enumerate(JUMPS, 1):
        pts += [(x, r - 1), (x, r)] if r > 1 else [(x, r)]
    b.polyline([(x, UP * y) for x, y in pts + [(NMAX, len(JUMPS))]], color="series1", width=1.3)
    b.label((24, UP * math.sqrt(48)), r"\sqrt{2n}", pos="above left", color="series2", gap=3)
    b.label((36, UP * 7), "r", pos="below right", color="series1", gap=4)
