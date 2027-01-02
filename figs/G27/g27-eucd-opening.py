"""G27, Chapter 6, fig:eucd-opening. Two partitions of the square that meet.

The square I^2 is drawn as [0, 3] x [0, 3]. The partition L_1 between the left side A_1 and the right side B_1 is
the curve x = a(y) = 1.5 + 0.35 sin(2.1 y) + 0.15 sin(5 y), and the partition L_2 between the bottom A_2 and the
top B_2 is the curve y = b(x) = 1.35 + 0.3 sin(2.4 x + 0.5). The program finds the common point by bisection on
x - a(b(x)) and checks that each label keeps a distance from both curves and from the sides.
"""

import math

from mhb.figlib import FULL, figure

S = 3.0
N = 150


def a(y):
    return 1.5 + 0.35 * math.sin(2.1 * y) + 0.15 * math.sin(5 * y)


def b(x):
    return 1.35 + 0.3 * math.sin(2.4 * x + 0.5)


YS = [S * k / N for k in range(N + 1)]
L1 = [(a(y), y) for y in YS]
L2 = [(x, b(x)) for x in YS]
assert all(0.5 < p[0] < 2.5 for p in L1) and all(0.5 < p[1] < 2.5 for p in L2)

# the common point: g(x) = x - a(b(x)) changes sign on [0.5, 2.5]
lo, hi = 0.5, 2.5
assert lo - a(b(lo)) < 0 < hi - a(b(hi))
for _ in range(60):
    mid = (lo + hi) / 2
    if mid - a(b(mid)) < 0:
        lo = mid
    else:
        hi = mid
PX = (lo + hi) / 2
P = (PX, b(PX))
assert abs(P[0] - a(P[1])) < 1e-9


def dist_to(curve, q):
    return min(math.hypot(q[0] - u, q[1] - v) for u, v in curve)


LABELS = {"L_1": (a(2.75) + 0.28, 2.75), "L_2": (2.72, b(2.72) + 0.28), "U_1": (0.45, 2.55),
          "W_1": (2.55, 0.45)}
for q in LABELS.values():
    assert dist_to(L1, q) > 0.22 and dist_to(L2, q) > 0.22
    assert 0.2 < q[0] < S - 0.2 and 0.2 < q[1] < S - 0.2

# the label p goes to the upper right of the common point, in the wide angle between L_1 (upward) and L_2
# (to the right); above left it touched L_2, which rises to the left of p
PLABEL = (P[0] + 0.17, P[1] + 0.17)
assert dist_to(L1, PLABEL) > 0.14 and dist_to(L2, PLABEL) > 0.14

ALT = ("A square with the sides labelled A_1 on the left, B_1 on the right, A_2 at the bottom and B_2 at the top. "
       "A wavy curve L_1 runs from the bottom side to the top side, and a wavy curve L_2 runs from the left side to "
       "the right side. U_1 marks the part left of L_1 and W_1 the part right of it. The two curves meet at a "
       "marked point p.")


@figure("g27-eucd-opening", size=(FULL * 0.75, 2.7), panels=1, alt=ALT)
def plot(c):
    c.polygon([(0, 0), (S, 0), (S, S), (0, S)], color="ink", width=0.8)
    c.curve(L1, color="accent", width=1.6)
    c.curve(L2, color="ink", width=1.4)
    c.point(P, None, color="ink")
    c.label(PLABEL, "p", pos="center", color="ink")
    for text, q in LABELS.items():
        col = "accent" if text in ("L_1", "U_1", "W_1") else "ink"
        c.label(q, text, pos="center", color=col)
    c.label((0, S / 2), "A_1", pos="left")
    c.label((S, S / 2), "B_1", pos="right")
    c.label((S / 2, 0), "A_2", pos="below")
    c.label((S / 2, S), "B_2", pos="above")
    c.view(-0.5, S + 0.5, -0.35, S + 0.35)
