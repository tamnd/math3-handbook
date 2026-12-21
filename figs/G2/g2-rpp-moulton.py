"""G2, Chapter 8, fig:rpp-moulton. The Moulton plane, where Desargues's theorem fails.

The points are those of R^2. The lines are the vertical lines, the lines of slope at least 0, and for each m < 0
and each a the broken line that is y = m(x - a) above the x axis and y = (m/2)(x - a) below it. The program builds
the Moulton line through two points, finds the meets of lines by bisection, and checks that for the two triangles
drawn, in perspective from O, the points P, Q and R are not on one Moulton line.
"""

import numpy as np

from mhb.figlib import figure


def mline(p, q):
    """The Moulton line through p and q (not on one vertical line): ('o', s, b) or ('b', m, a)."""
    if p[0] > q[0]:
        p, q = q, p
    s = (q[1] - p[1]) / (q[0] - p[0])
    if s >= 0:
        return ("o", s, p[1] - s * p[0])
    if p[1] >= 0 and q[1] >= 0:
        m = s
    elif p[1] <= 0 and q[1] <= 0:
        m = 2 * s
    else:
        m = (2 * q[1] - p[1]) / (q[0] - p[0])
    a = p[0] - p[1] / m if p[1] >= 0 else p[0] - 2 * p[1] / m
    return ("b", m, a)


def ev(L, x):
    if L[0] == "o":
        return L[1] * x + L[2]
    m, a = L[1], L[2]
    return m * (x - a) if x <= a else (m / 2) * (x - a)


def meet(L, M, x0=-20.0, x1=20.0, n=4000):
    xs = np.linspace(x0, x1, n)
    f = [ev(L, x) - ev(M, x) for x in xs]
    for i in range(n - 1):
        if f[i] * f[i + 1] <= 0:
            lo, hi = xs[i], xs[i + 1]
            for _ in range(80):
                mid = (lo + hi) / 2
                if (ev(L, lo) - ev(M, lo)) * (ev(L, mid) - ev(M, mid)) <= 0:
                    hi = mid
                else:
                    lo = mid
            return np.array([lo, ev(L, lo)])
    raise ValueError("no meet")


O = np.array([-0.19, -0.69])
SL, T1, T2 = (0.26, 0.93, 1.59), (0.88, 0.91, 0.55), (1.43, 2.41, 1.7)
D = [np.array([1.0, s]) / np.hypot(1.0, s) for s in SL]
X = [O + T1[i] * D[i] for i in range(3)]
Y = [O + T2[i] * D[i] for i in range(3)]
PAIRS = ((0, 1), (0, 2), (1, 2))
SIDES = [(mline(X[i], X[j]), mline(Y[i], Y[j])) for i, j in PAIRS]
P, Q, R = (meet(a, b) for a, b in SIDES)
for L, (i, j) in zip((s[0] for s in SIDES), PAIRS):
    assert abs(ev(L, X[i][0]) - X[i][1]) < 1e-9 and abs(ev(L, X[j][0]) - X[j][1]) < 1e-9
PQ = mline(P, Q)
GAP = abs(ev(PQ, R[0]) - R[1])
assert GAP > 1.0          # R is far from the Moulton line through P and Q

ALT = ("The x axis is drawn faint. Two triangles, ABC and A'B'C', are in perspective from a point O below the "
       "axis. Some of their sides cross the axis with negative slope and bend there, steeper above the axis. "
       "Corresponding sides meet at P, Q and R. The Moulton line through P and Q, drawn dashed, misses R.")

NAMES = ("A", "B", "C")


def draw(c, L, x0, x1, **kw):
    xs = np.linspace(x0, x1, 2)
    if L[0] == "b" and x0 < L[2] < x1:
        xs = np.array([x0, L[2], x1])
    c.path([(x, ev(L, x)) for x in xs], **kw)


@figure("g2-rpp-moulton", size=(4.6, 2.8), alt=ALT)
def moulton(c):
    c.segment((-0.6, 0.0), (5.2, 0.0), color="muted", width=0.5)
    for k in range(3):
        c.segment(O, Y[k] + 0.15 * D[k], color="muted", width=0.6)
    for (L1, L2), m, (i, j) in zip(SIDES, (P, Q, R), PAIRS):
        for L, T in ((L1, X), (L2, Y)):
            xs = [T[i][0], T[j][0], m[0]]
            draw(c, L, min(xs) - 0.1, max(xs) + 0.1, color="series1" if T is X else "series2", width=0.8)
    draw(c, PQ, 0.5, 5.2, color="series3", width=1.2, dash="dashed")
    c.point(O, "O", pos="below left")
    # Each label sits in the widest gap between the lines through its point.
    for k, (px, py) in enumerate(((-110, 160), (-20, "above left"), ("above left", "above left"))):
        c.point(X[k], NAMES[k], pos=px, color="series1", halo=k == 1)
        c.point(Y[k], NAMES[k] + "'", pos=py, color="series2", halo=k == 0)
    for p, n, pos in ((P, "P", -20), (Q, "Q", 80), (R, "R", "below right")):
        c.point(p, n, pos=pos, halo=n == "P")
