"""N20, Chapter 10, fig:vrfd-network. The descent of alg:vrfd-gradient for four fixed points and two free nodes.

(a) The unit square. (b) The rectangle of width 1/2 and height 1, where the two nodes meet and the program stops. (c) The same four points
with one node for the upper and one for the lower side. The program runs the descent and checks the three lengths of the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

SIDES = [(0, 4), (1, 4), (4, 5), (5, 2), (5, 3)]      # the nodes 4 and 5 belong to the left and to the right side
ENDS = [(0, 4), (2, 4), (4, 5), (5, 1), (5, 3)]       # the nodes 4 and 5 belong to the lower and to the upper side


def measure(p, cells):
    d = np.array([p[b] - p[a] for a, b in cells])
    l = np.hypot(d[:, 0], d[:, 1])
    g = np.zeros_like(p)
    for (a, b), v, s in zip(cells, d, l):
        g[a] -= v / s
        g[b] += v / s
    g[:4] = 0
    return l.sum(), g, l.min()


def descend(p, cells, eps=1e-6, tiny=1e-3):
    t, (total, g, least) = 1.0, measure(p, cells)
    for _ in range(100000):
        if least < tiny:
            return p, total, False
        g2 = (g * g).sum()
        if g2 <= eps * eps:
            return p, total, True
        while True:
            q = p - t * g
            new = measure(q, cells)
            if new[0] <= total - t * g2 / 2:
                break
            t /= 2
        p, (total, g, least) = q, new
        t *= 2
    raise ValueError("no end")


def start(w, a, b):
    return np.array([(-w / 2, -0.5), (-w / 2, 0.5), (w / 2, -0.5), (w / 2, 0.5), a, b], dtype=float)


RUNS = [(start(1, (-0.12, 0.24), (0.14, -0.2)), SIDES), (start(0.5, (-0.13, 0.16), (0.13, -0.1)), SIDES),
        (start(0.5, (0.1, -0.1), (-0.09, 0.08)), ENDS)]
OUT = [descend(p, cells) for p, cells in RUNS]
assert [done for _, _, done in OUT] == [True, False, True]
for (_, total, _), want, tol in zip(OUT, (1 + math.sqrt(3), math.sqrt(5), 1 + math.sqrt(3) / 2), (1e-9, 2e-3, 1e-9)):
    assert abs(total - want) < tol, (total, want)
ALT = ("Four points are the corners of a rectangle, and two free nodes are joined to them and to each other. (a) A square. The dashed network at the start is "
       "crooked. The solid one at the end has two triple points on a horizontal middle segment. (b) A narrow rectangle. The two triple points have come "
       "together, and the network looks like the two diagonals. (c) The same rectangle with a network whose middle segment is "
       "vertical, with a triple point near the upper side and one near the lower side.")


@figure("n20-vrfd-network", size=(FULL * 0.95, 2.0), panels=3, share=True, ratios=(1.3, 1, 1), alt=ALT)
def draw(*cs):
    for c, (p, cells), (q, total, _) in zip(cs, RUNS, OUT):
        for a, b in cells:
            c.segment(p[a], p[b], color="muted", width=0.7, dash="dashed")
        for a, b in cells:
            c.segment(q[a], q[b], color="accent", width=1.4)
        for k in range(4):
            c.point(p[k])
        for k in (4, 5):
            c.point(p[k], color="muted", hollow=True)
            c.point(q[k], color="accent")
        c.caption = f"length ${total:.4f}$"
