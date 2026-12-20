"""T4, Chapter 5, fig:tdsc-map.

The descent map of y^2 = x^3 - 36x, with roots e = (0, 6, -6). Left: the points T1 = (0, 0), T2 = (6, 0),
T3 = (-6, 0), P = (-3, 9), 2P = (25/4, -35/8) and P + T1 = (12, 36). Right: each point and its image delta(P), the
pair of squarefree parts of x - e1 and x - e2, with the special values at T1 and T2. The points O and 2P land on
(1, 1), and delta(P + T1) = (3, 6) is the product of delta(P) = (-3, -1) and delta(T1) = (-1, -6) modulo squares.

The method: the program adds points with exact fractions, computes delta by taking squarefree parts, and checks that
delta is a homomorphism on the points shown.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

E = (0, 6, -6)


def on(p):
    x, y = p
    return y * y == (x - E[0]) * (x - E[1]) * (x - E[2])


def add(p, q):
    (x1, y1), (x2, y2) = p, q
    lam = (3 * x1 * x1 - 36) / (2 * y1) if p == q else (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return (x3, lam * (x1 - x3) - y1)


def sqf(q):
    q = Fr(q)
    m = q.numerator * q.denominator
    s = -1 if m < 0 else 1
    m = abs(m)
    d, k = 1, 2
    while k * k <= m:
        while m % (k * k) == 0:
            m //= k * k
        if m % k == 0:
            d *= k
            m //= k
        k += 1
    return s * d * m


def delta(p):
    if p is None:
        return (1, 1)
    x, _ = p
    if x == E[0]:
        return (sqf((E[0] - E[1]) * (E[0] - E[2])), sqf(x - E[1]))
    if x == E[1]:
        return (sqf(x - E[0]), sqf((E[1] - E[0]) * (E[1] - E[2])))
    return (sqf(x - E[0]), sqf(x - E[1]))


def mul(a, b):
    return (sqf(a[0] * b[0]), sqf(a[1] * b[1]))


T1, T2, T3 = (Fr(0), Fr(0)), (Fr(6), Fr(0)), (Fr(-6), Fr(0))
P = (Fr(-3), Fr(9))
P2, PT = add(P, P), add(P, T1)
assert all(on(q) for q in (T1, T2, T3, P, P2, PT))
assert P2 == (Fr(25, 4), Fr(-35, 8)) and PT == (12, 36)
ROWS = [("O", None), ("2P", P2), ("T_1", T1), ("T_2", T2), ("T_3", T3), ("P", P), ("P + T_1", PT)]
IMG = {nm: delta(q) for nm, q in ROWS}
assert IMG["O"] == IMG["2P"] == (1, 1)
assert IMG["T_1"] == (-1, -6) and IMG["T_2"] == (6, 2) and IMG["T_3"] == (-6, -3)
assert IMG["P"] == (-3, -1) and IMG["P + T_1"] == (3, 6) == mul(IMG["P"], IMG["T_1"])
assert mul(IMG["T_1"], IMG["T_2"]) == IMG["T_3"]


def oval(a, b, n=160):
    xs = [a + (b - a) * (1 - math.cos(math.pi * k / n)) / 2 for k in range(n + 1)]
    top = [(x, math.sqrt(max(x ** 3 - 36 * x, 0))) for x in xs]
    return top + [(x, -y) for x, y in reversed(top)][1:]


def branch(a, b, n=200):
    xs = [a + (b - a) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(x ** 3 - 36 * x, 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


ALT = ("Two panels. Left: the curve y^2 = x^3 - 36x, an oval and a branch, with dots T1 at the origin, T2 at "
       "(6, 0), T3 at (-6, 0), P at (-3, 9), 2P at (25/4, -35/8) and P + T1 at (12, 36). Right: two columns joined "
       "by arrows. O and 2P both point to (1, 1); T1 to (-1, -6); T2 to (6, 2); T3 to (-6, -3); P to (-3, -1); and "
       "P + T1 to (3, 6).")


def pair(d):
    return rf"({d[0]}, {d[1]})"


@figure("t4-tdsc-map", size=(FULL, 2.8), panels=2, share=False, aspect="auto", ratios=(1.25, 1.0), alt=ALT)
def descent_map(a, b):
    a.view(-9.0, 15.5, -44.0, 44.0)
    a.axes(-8.5, 14.6, -42.0, 42.0, xticks=(), yticks=(), zero="", over=0.4)
    a.curve(oval(-6.0, 0.0))
    a.curve(branch(6.0, 13.4))
    a.point((0, 0), "T_1", pos="below right")
    a.point((6, 0), "T_2", pos="below left")
    a.point((-6, 0), "T_3", pos="below left")
    a.point((-3, 9), "P", pos="above")
    a.point((float(P2[0]), float(P2[1])), "2P", pos="right")
    a.point((12, 36), "P + T_1", pos="left")
    a.caption = "Points of $E(\\mathbb{Q})$"
    b.view(-0.6, 6.4, -0.6, 7.6)
    ys = {nm: 7.0 - k for k, (nm, _) in enumerate(ROWS)}
    targets = {}
    for nm, _ in ROWS:
        targets.setdefault(IMG[nm], len(targets))
    ty = {d: 6.5 - 1.08 * k for d, k in targets.items()}
    for d, y in ty.items():
        b.label((4.6, y), pair(d), pos="right")
    for nm, _ in ROWS:
        y = ys[nm]
        b.label((1.2, y), nm, pos="left")
        b.arrow((1.35, y), (4.45, ty[IMG[nm]]), color="muted")
    b.caption = "Images $\\delta(P)$"
