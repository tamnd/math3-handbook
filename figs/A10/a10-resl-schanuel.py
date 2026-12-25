"""A10, Chapter 3, fig:resl-schanuel. The pullback W of two epis P -> M and P' -> M.

The colored row K -> W -> P' and the colored column K' -> W -> P are exact. The program checks this for P = Z/4,
P' = (Z/4)^2 and M = Z/2: the projections of W are onto, and their kernels are K and K'.
"""

from itertools import product

from mhb.figlib import FULL, figure

P, Q = list(range(4)), list(product(range(4), repeat=2))
W = [(a, b) for a in P for b in Q if a % 2 == sum(b) % 2]
K, KQ = [a for a in P if a % 2 == 0], [b for b in Q if sum(b) % 2 == 0]
assert {b for _, b in W} == set(Q) and {a for a, _ in W} == set(P)
assert [a for a, b in W if b == (0, 0)] == K and [b for a, b in W if a == 0] == KQ
assert len(W) == len(K) * len(Q) == len(KQ) * len(P)

ALT = ("A grid of three rows and three columns. The middle row is K, W, P prime, and the middle column is K prime, W, P, "
       "both colored. The lower row is K, P, M and the right column is K prime, P prime, M. The two copies of K and the "
       "two copies of K prime are joined by double lines.")

X = [0.0, 2.0, 4.0]
Y = [0.0, 1.1, 2.2]


def onto(c, p, q, horizontal, **kw):
    c.arrow(p, q, **kw)
    r = (q[0] - 0.09, q[1]) if horizontal else (q[0], q[1] + 0.09)
    c.arrow(p, r, **kw)


@figure("a10-resl-schanuel", size=(FULL, 2.6), alt=ALT)
def schanuel(c):
    for x, y, t, col in ((0, 0, "K", "ink"), (1, 0, "P", "accent"), (2, 0, "M", "ink"), (0, 1, "K", "accent"),
                         (1, 1, "W", "accent"), (2, 1, "P'", "accent"), (1, 2, "K'", "accent"), (2, 2, "K'", "ink")):
        c.label((X[x], Y[y]), t, pos="center", color=col)
    for y, col, w in ((0, "muted", 0.6), (1, "accent", 1.0)):
        c.arrow((X[0] + 0.24, Y[y]), (X[1] - 0.26, Y[y]), color=col, width=w)
        onto(c, (X[1] + 0.26, Y[y]), (X[2] - 0.26, Y[y]), True, color=col, width=w)
    for x, col, w in ((2, "muted", 0.6), (1, "accent", 1.0)):
        c.arrow((X[x], Y[2] - 0.22), (X[x], Y[1] + 0.22), color=col, width=w)
        onto(c, (X[x], Y[1] - 0.22), (X[x], Y[0] + 0.22), False, color=col, width=w)
    for e in (-0.03, 0.03):
        c.segment((X[0] + e, Y[1] - 0.24), (X[0] + e, Y[0] + 0.24), color="muted", width=0.6)
        c.segment((X[1] + 0.3, Y[2] + e), (X[2] - 0.3, Y[2] + e), color="muted", width=0.6)
    c.label((X[1] + 1.0, Y[0]), "f", pos="below", color="muted")
    c.label((X[2], 0.5 * Y[1]), "f'", pos="right", color="muted")
