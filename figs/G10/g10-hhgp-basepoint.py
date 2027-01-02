"""G10, Chapter 1, fig:hhgp-basepoint. The map gamma f of eq:hhgp-drag for n = 2.

Put c = (1/2, 1/2) and m(s) = 2 |s - c|_inf. Where m(s) <= 1/2, gamma f is f(c + 2 (s - c)), so the inner square
[1/4, 3/4]^2 carries f shrunk to half size. Where m(s) >= 1/2, gamma f is gamma(2 - 2 m(s)), constant on each square
ring m = const. The program draws the rings m = 1/2, 5/8, 3/4, 7/8 and 1 in five series colours, and on the right the
path gamma with the points gamma(2 - 2 m) in the same colours. It checks that m = 1/2 is the boundary of the inner
square and m = 1 the boundary of I^2, that the ring m = 1/2 goes to gamma(1) = x_1 and the boundary to gamma(0) = x_0,
and that the two formulas agree on m = 1/2, where f(c + 2 (s - c)) is a value of f on the boundary of I^2.
"""

import numpy as np

from mhb.figlib import FULL, figure

C = np.array([0.5, 0.5])
LEVELS = [0.5, 0.625, 0.75, 0.875, 1.0]
COLORS = ["series1", "series2", "series3", "series4", "series5"]


def m(s):
    return 2 * np.max(np.abs(np.asarray(s) - C))


def ring(level):
    h = level / 2
    return [tuple(C + h * np.array(v)) for v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


assert ring(0.5)[0] == (0.25, 0.25) and ring(0.5)[2] == (0.75, 0.75)
assert ring(1.0)[0] == (0.0, 0.0) and ring(1.0)[2] == (1.0, 1.0)
for lv in LEVELS:
    for p in ring(lv):
        assert abs(m(p) - lv) < 1e-12
# on m = 1/2 the point c + 2 (s - c) lies on the boundary of I^2
for p in ring(0.5):
    q = C + 2 * (np.array(p) - C)
    assert min(q.min(), 1 - q.max()) < 1e-12
TS = [2 - 2 * lv for lv in LEVELS]
assert TS[0] == 1 and TS[-1] == 0


def gamma(t):
    """A path in the plane from x_0 = gamma(0) to x_1 = gamma(1)."""
    t = np.asarray(t, dtype=float)
    return np.stack([2.2 * t, 0.5 * np.sin(np.pi * t) + 0.3 * t], axis=-1)


PATH = gamma(np.linspace(0, 1, 121))

ALT = ("Two pictures. Left: a square with a smaller tinted square in its middle, half its size, that carries the label "
       "f. Between the two squares lie five nested square outlines in five colours, from the edge of the inner square "
       "out to the edge of the big square. Right: a curved path gamma from the point x zero to the point x one, with "
       "five coloured dots on it. The dot of each colour is the value of gamma f on the square of that colour; the "
       "inner square goes to x one and the outer edge to x zero.")


@figure("g10-hhgp-basepoint", size=(FULL * 0.75, 1.9), panels=2, share=False, ratios=[1, 1.5], alt=ALT)
def plot(a, b):
    a.region(ring(0.5), color="muted", k=0.85)
    for lv, col, dash in zip(LEVELS, COLORS, ["solid", "dashed", "dotted", "dash dot", "solid"]):
        a.path(ring(lv), color=col, width=1.2, dash=dash, closed=True)
    a.label(tuple(C), "f", pos="center", size="footnotesize")
    a.view(-0.08, 1.08, -0.08, 1.08)

    b.path(PATH, color="ink", width=1.0)
    for t, col in zip(TS, COLORS):
        b.point(tuple(gamma(t)), color=col, r=2.2)
    b.label(tuple(gamma(0.0)), "x_0", pos="below", gap=4)
    b.label(tuple(gamma(1.0)), "x_1", pos="right", gap=4)
    b.label(tuple(gamma(0.5)), r"\gamma", pos="below", gap=7)
    b.view(-0.3, 2.6, -0.35, 1.0)
