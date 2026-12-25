"""N3, Chapter 14, fig:sw-proof-cover.

The first step of the proof of the lattice theorem on K = [0, 1]. The function is
f(t) = 0.45 + 0.25 sin(2 pi t) + 0.15 t, the fixed point is x = 0.5 and eps = 0.12. For y = 0.05, 0.3, 0.9 the
function h_y is the line through (x, f(x)) and (y, f(y)), so h_y agrees with f at x and y. The open set
U_y = {t : h_y(t) > f(t) - eps} is shown as a bar under the axis.

The method: the program computes the sets U_y on a grid as unions of intervals, checks that they cover [0, 1], and
checks that max(h_y) > f - eps on the grid.
"""

import math

from mhb.figlib import FULL, figure

X, EPS = 0.5, 0.12
YS = (0.05, 0.3, 0.9)
COLS = ("series1", "series2", "series3")


def f(t):
    return 0.45 + 0.25 * math.sin(2 * math.pi * t) + 0.15 * t


def h(y):
    s = (f(y) - f(X)) / (y - X)
    return lambda t: f(X) + s * (t - X)


TS = [j / 10000 for j in range(10001)]
HS = [h(y) for y in YS]
assert all(abs(hy(X) - f(X)) < 1e-12 and abs(hy(y) - f(y)) < 1e-12 for hy, y in zip(HS, YS))
assert all(max(hy(t) for hy in HS) > f(t) - EPS for t in TS)


def runs(hy):
    out, start = [], None
    for t in TS:
        inside = hy(t) > f(t) - EPS
        if inside and start is None:
            start = t
        if not inside and start is not None:
            out.append((start, t))
            start = None
    if start is not None:
        out.append((start, 1.0))
    return out


RUNS = [runs(hy) for hy in HS]
assert [len(r) for r in RUNS] == [2, 1, 2]
ALT = ("A wavy function f on [0, 1] inside a shaded band of half-width epsilon, and three straight lines that each "
       "meet f at the fixed point x and at one other point y1, y2 or y3. Below the axis, three rows of bars in the "
       "colours of the lines mark where each line is above the lower edge of the band, two of them with a gap; "
       "together the bars cover [0, 1].")


@figure("n3-sw-proof-cover", size=(FULL * 0.85, 2.6), aspect="auto", alt=ALT)
def proof_cover(a):
    a.axes(0, 1.05, -0.36, 1.1, xlabel="t", ylabel="", xticks=[YS[0], YS[1], X, YS[2], 1], yticks=[],
           xticklabels=["y_1", "y_2", "x", "y_3", "1"], yticklabels=[])
    lo = [(t, f(t) - EPS) for t in TS[::100]]
    hi = [(t, f(t) + EPS) for t in TS[::100]]
    a.region(lo + hi[::-1], color="muted", k=0.8)
    a.function(f, 0, 1, n=300, color="ink", width=1.0)
    for hy, y, col, rr, j in zip(HS, YS, COLS, RUNS, range(3)):
        a.function(hy, 0, 1, n=2, color=col, width=0.8, ymax=1.1)
        a.point((y, f(y)), r=1.5, color=col)
        lev = -0.18 - 0.07 * j
        for s, e in rr:
            a.segment((s, lev), (e, lev), color=col, width=2.2)
    a.point((X, f(X)), r=1.8, color="ink")
    a.label((0.27, f(0.27)), "f", pos="below", size="footnotesize")
