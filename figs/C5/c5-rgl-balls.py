"""C5, Chapter 4, fig:rgl-balls. Why the l1 ball gives zeros. The quadratic q(b) = (b - c)^T Q (b - c) with
c = (1.6, 0.4) and Q = [[1, 0.4], [0.4, 1]] has its least value at c. Its level sets are ellipses around c. Left:
the least value over the disc ||b||_2 <= 1 is at a point with two nonzero coordinates. Right: the least value over
the l1 ball |b_1| + |b_2| <= 1 is at the corner (1, 0). The program finds both points and checks the optimality
conditions."""

import numpy as np

from mhb.figlib import FULL, figure

C = np.array([1.6, 0.4])
Q = np.array([[1.0, 0.4], [0.4, 1.0]])


def q(b):
    d = b - C
    return d @ Q @ d


def ridge_point():
    """The point of the unit circle where q is least: b = (Q + mu I)^{-1} Q c with ||b|| = 1, by bisection on mu."""
    lo, hi = 0.0, 10.0
    for _ in range(200):
        mu = (lo + hi) / 2
        b = np.linalg.solve(Q + mu * np.eye(2), Q @ C)
        lo, hi = (mu, hi) if np.linalg.norm(b) > 1 else (lo, mu)
    return b


R2 = ridge_point()
L1 = np.array([1.0, 0.0])
T = np.linspace(0, 2 * np.pi, 20001)
circle = np.c_[np.cos(T), np.sin(T)]
diamond = circle / np.abs(circle).sum(1)[:, None]
assert abs(q(R2) - min(q(b) for b in circle)) < 1e-6 and np.all(R2 > 0.2)
assert abs(q(L1) - min(q(b) for b in diamond)) < 1e-12
grad = Q @ (L1 - C)
assert abs(grad[1]) < -grad[0]  # -grad lies inside the normal cone of the l1 ball at the corner (1, 0)
assert [round(v, 2) for v in R2] == [0.92, 0.39]

ALT = ("Two panels with the same tilted ellipses around the point c = (1.6, 0.4), the level sets of a quadratic. "
       "Left: the unit disc, and the smallest ellipse that touches it meets it at about (0.92, 0.39), where both "
       "coordinates are nonzero. Right: the unit square turned by 45 degrees, the l1 ball, and the smallest "
       "ellipse that touches it meets it at the corner (1, 0) on the horizontal axis.")


def ellipse(level, m=240):
    w, V = np.linalg.eigh(Q)
    t = np.linspace(0, 2 * np.pi, m)
    return [tuple(C + V @ (np.sqrt(level / w) * np.array([np.cos(s), np.sin(s)]))) for s in t]


@figure("c5-rgl-balls", size=(FULL, 2.4), panels=2, aspect="equal", alt=ALT)
def balls(a, b):
    for c, ball, sol, name in ((a, circle[::200], R2, r"\lVert b \rVert_2 \le 1"),
                               (b, diamond[::200], L1, r"\lVert b \rVert_1 \le 1")):
        c.axes(-1.3, 3.0, -1.2, 1.7, xlabel="b_1", ylabel="b_2", xticks=[-1, 1], yticks=[-1, 1], over=0.2,
               bare=("x1", "x-1", "y1", "y-1"))
        for p, lab, pos in (((-1, 0), "-1", "below left"), ((0, 1), "1", "above left"), ((0, -1), "-1", "below left")):
            c.label(p, lab, pos=pos, size="footnotesize", gap=4)
        c.region([tuple(p) for p in ball], color="accent")
        c.path([tuple(p) for p in ball], color="accent", width=0.9, closed=True)
        lev = q(sol)
        for extra in (0.3, 0.6):
            c.path(ellipse(lev + extra), color="muted", width=0.6)
        c.path(ellipse(lev), color="ink", width=0.9)
        c.point(tuple(C), label="c", pos="above right", color="ink", r=1.5)
        c.point(tuple(sol), color="accent", r=2.0)
        c.label((-1.0, -1.0), name, pos="center", size="footnotesize", halo=True)
