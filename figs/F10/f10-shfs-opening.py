"""F10, Chapter 3, fig:shfs-opening. Bounded functions on growing intervals, and the function that they glue to.

The presheaf B of bounded continuous functions on the open sets of the line has the sections s_n(x) = x on
U_n = (-n, n) for n = 1, 2, 3, and so on. The program checks on sample points that s_m and s_n agree on U_m and U_n
for m < n, computes the least bound of s_n on U_n from samples, and checks that it is n. The glued function is x on
the whole line, and the program checks that its least bound on (-m, m) grows without limit, so it is not a section of
B on the line.
"""

import numpy as np

from mhb.figlib import FULL, figure

NS = (1, 2, 3)
COLORS = {1: "series1", 2: "series2", 3: "series3"}


def piece(n):
    return lambda x: np.asarray(x, dtype=float)


for m in NS:
    for n in NS:
        if m < n:
            xs = np.linspace(-m, m, 401)[1:-1]
            assert np.max(np.abs(piece(m)(xs) - piece(n)(xs))) < 1e-12


def bound(f, n, k=200001):
    """The least bound of |f| on (-n, n), from samples."""
    xs = np.linspace(-n, n, k)[1:-1]
    return float(np.max(np.abs(f(xs))))


BOUND = {n: bound(piece(n), n) for n in NS}
for n in NS:
    assert abs(BOUND[n] - n) < 1e-3 and BOUND[n] < n


def glued(x):
    x = np.asarray(x, dtype=float)
    n = np.floor(np.abs(x)) + 1          # the least n with x in U_n
    return np.where(np.abs(x) < n, piece(1)(x), np.nan)


for m in (1, 10, 100, 1000):
    assert bound(glued, m) > m - 0.1    # no bound on the line
XS = np.linspace(-3.6, 3.6, 7)
assert np.max(np.abs(glued(XS) - XS)) < 1e-12

ALT = ("Two panels with axes. In the first, the line y equals x is drawn on the intervals from minus 1 to 1, minus 2 "
       "to 2 and minus 3 to 3 in three colors, and for each interval two dashed horizontal lines at heights n and "
       "minus n over the interval show its bound. In the second, the line y equals x runs across the whole window "
       "with arrows at both ends.")

R = 3.6


@figure("f10-shfs-opening", size=(FULL, 2.3), panels=2, alt=ALT)
def opening(a, b):
    for c in (a, b):
        c.view(-R - 0.3, R + 0.6, -R - 0.3, R + 0.6)
        c.axes(-R, R, -R, R, xticks=(-3, -2, -1, 1, 2, 3), yticks=(), xlabel="x", ylabel="", zero="")
    for n in reversed(NS):
        col = COLORS[n]
        for y in (n, -n):
            a.segment((-n, y), (n, y), color=col, dash="dashed")
        a.label((-n, n), f"{BOUND[n]:.0f}", pos="left", color=col, size="footnotesize", gap=3.0)
        xs = np.linspace(-n, n, 3)
        a.curve(np.stack([xs, piece(n)(xs)], axis=1), color=col, width=1.2 + 0.9 * (n - 1))
    a.caption = "$x$ on $(-n, n)$, bound $n$"
    xs = np.linspace(-R, R, 3)
    b.curve(np.stack([xs, glued(xs)], axis=1), color="ink", arrow="<->")
    b.caption = "the glued function $x$"
