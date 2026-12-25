"""N11, Chapter 7, fig:ecz-split. The good and the bad part of a function on (0, 1) at the height 1.

The integrals over dyadic intervals come from the midpoint rule on 1024 cells. The program checks g <= 2,
mean(b) = 0 on each stopping interval, and f <= 1 outside.
"""

import math

from mhb.figlib import FULL, figure

N, T = 1024, 1.0


def f(x):
    return 0.32 + 3.4 * math.exp(-((x - 0.29) / 0.035) ** 2) + 1.5 * math.exp(-((x - 0.71) / 0.055) ** 2) \
        + 0.25 * math.sin(9 * x)


V = [f((i + 0.5) / N) for i in range(N)]
assert min(V) > 0 and sum(V) / N < T


def mean(a, h):
    return sum(V[a:a + h]) / h


STOPS, TODO = [], [(0, N)]
while TODO:
    A, SIDE = TODO.pop()
    HALF = SIDE // 2
    for B in (A, A + HALF):
        if mean(B, HALF) > T:
            STOPS.append((B, HALF))
        elif HALF > 1:
            TODO.append((B, HALF))
STOPS.sort()
INSIDE = {i for a, h in STOPS for i in range(a, a + h)}
GOOD = list(V)
for A, H in STOPS:
    assert T < mean(A, H) <= 2 * T
    GOOD[A:A + H] = [mean(A, H)] * H
BAD = [v - g for v, g in zip(V, GOOD)]
assert all(V[i] <= T for i in range(N) if i not in INSIDE) and max(GOOD) <= 2 * T
assert all(abs(sum(BAD[a:a + h])) < 1e-9 for a, h in STOPS) and 3 <= len(STOPS) <= 12


def pieces(vals):
    """The graph as polylines, cut at the ends of the stopping intervals, where g and b jump."""
    cuts = sorted({0, N} | {a for a, h in STOPS} | {a + h for a, h in STOPS})
    for a, b in zip(cuts, cuts[1:]):
        pts = [(i + 0.5) / N for i in range(a, b)]
        yield [(a / N, vals[a])] + list(zip(pts, vals[a:b]))[1:-1:3] + [(b / N, vals[b - 1])]


WHOLE = [[(0, V[0])] + [((i + 0.5) / N, V[i]) for i in range(0, N, 3)] + [(1, V[-1])]]   # f has no jump

ALT = ("(a) A positive curve with a high peak near 0.3 and a lower peak near 0.7. The intervals under the peaks are "
       "shaded, and a dashed line has the height 1. (b) The same curve outside the shaded intervals, with "
       "horizontal pieces between 1 and 2 in place of the peaks. (c) A curve that is 0 outside the shaded intervals "
       "and goes above and below 0 inside.")


@figure("n11-ecz-split", size=(FULL * 0.98, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def draw(one, two, three):
    for c, vals, name, lo, ys in ((one, V, "f", 0, [1, 2, 3]), (two, GOOD, "g", 0, [1, 2, 3]),
                                  (three, BAD, "b", -1.5, [-1, 0, 1, 2])):
        c.axes(0, 1, lo, 4 if lo == 0 else 2.5, xlabel="x", ylabel=name, xticks=[1], yticks=ys, over=0.12, origin=(0, lo))
        top = 3.8 if lo == 0 else 2.3
        for a, h in STOPS:
            c.region([(a / N, lo), ((a + h) / N, lo), ((a + h) / N, top), (a / N, top)], color="accent", k=0.86,
                     edge="light", width=0.4)
        if lo == 0:
            c.segment((0, T), (1, T), color="muted", width=0.8, dash="dashed")
        for pts in WHOLE if vals is V else pieces(vals):
            c.path(pts, color="accent", width=1.2)
