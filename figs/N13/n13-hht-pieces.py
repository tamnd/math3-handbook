"""N13, Chapter 3, fig:hht-pieces. The good and the bad part of a step function at the height 2.

f has the values 0, 0, 1, 4, 0, 0, 3, 0 on the unit intervals of [0, 8). For F(x) = (integral of f up to x) - 2 x the
rising sun lemma gives the open set where F(y) > F(x) for some y > x. The program finds this set, (3/2, 4) and
(11/2, 7), checks that the mean of f over each interval is 2, that f <= 2 outside, that the square of the norm of g is
16 = 2 * 8, and that the bad part has the integral 0 over each interval.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

V = [0, 0, 1, 4, 0, 0, 3, 0]
A = 2


def F(x):
    k = int(x)
    return sum(V[:k]) + (V[k] * (x - k) if k < 8 else 0) - A * x


GRID = [Fr(j, 4) for j in range(33)]
inside = [x for x in GRID if any(F(y) > F(x) for y in GRID if y > x)]
I = [(Fr(3, 2), Fr(4)), (Fr(11, 2), Fr(7))]
assert inside == [x for x in GRID if any(a < x < b for a, b in I)]


def integral(a, b):
    return F(b) + A * b - F(a) - A * a


for a, b in I:
    assert integral(a, b) == A * (b - a) and F(a) == F(b)
assert all(V[int(x)] <= A for x in GRID[:-1] if not any(a <= x < b for a, b in I))
assert sum(A * A * (b - a) for a, b in I) == 16 == A * sum(V)
assert all(V[int(x)] == 0 for x in GRID[:-1] if not any(a <= x < b for a, b in I))

ALT = ("Three panels over [0, 8]. Left: a step function with a step of height 1 on [2, 3), height 4 on [3, 4) and height "
       "3 on [6, 7), a dashed line at the height 2, and thick segments on the axis over (1.5, 4) and (5.5, 7). Middle: g, "
       "equal to 2 on the two intervals and 0 elsewhere. Right: b, with the values -2, -1, 2 on the first interval and "
       "-2, 1 on the second.")

CUTS = [Fr(k) for k in range(9)] + [Fr(3, 2), Fr(11, 2)]
CUTS.sort()


def g(x):
    return A if any(a <= x < b for a, b in I) else V[int(x)]


def steps(h):
    pts = []
    for a, b in zip(CUTS, CUTS[1:]):
        pts += [(float(a), float(h(a))), (float(b), float(h(a)))]
    return pts


assert [V[int(a)] - g(a) for a in CUTS[:-1]] == [0, 0, -2, -1, 2, 0, 0, -2, 1, 0]


@figure("n13-hht-pieces", size=(FULL * 0.95, 1.9), panels=3, share=True, aspect="auto", alt=ALT)
def pieces(one, two, three):
    for c, h, cap in ((one, lambda x: V[int(x)], "$f$"), (two, g, "$g$"), (three, lambda x: V[int(x)] - g(x), "$b$")):
        c.axes(0, 8, -2 if c is three else 0, 4, xlabel="x", ylabel="", xticks=[4, 7] if c is not three else [2, 8],
               yticks=[2, 4] if c is not three else [-2, 2, 4], over=0.5)
        pts = steps(h)
        c.path(pts, color="ink" if c is one else "accent", width=1.2)
        c.caption = cap
    one.segment((0, 2), (8, 2), color="muted", width=0.6, dash="dashed")
    one.label((8, 2), r"\alpha", pos="above", color="muted", size="scriptsize")
    for a, b in I:
        one.segment((float(a), 0), (float(b), 0), color="accent", width=2.6)
