"""A10, Chapter 7, fig:lieh-opening. The zeros of x^2 - t for three values of t.

The program checks the zeros, and that x^2 - t and its derivative 2x have a common zero only for t = 0.
"""

from math import isclose, sqrt

from mhb.figlib import FULL, figure

VALUES = ((0.0, "t = 0"), (0.5, "t > 0"), (1.44, "t > 0"))
GAP, W = 4.2, 1.6


def zeros(t):
    return [0.0] if t == 0 else [-sqrt(t), sqrt(t)]


for t, _ in VALUES:
    assert all(isclose(z * z, t, abs_tol=1e-12) for z in zeros(t))
    assert any(2 * z == 0 for z in zeros(t)) == (t == 0)
assert [len(zeros(t)) for t, _ in VALUES] == [1, 2, 2]

ALT = ("Three parabolas y = x squared minus t with a horizontal axis. For t = 0 the parabola touches the axis at one "
       "point, which has a ring around it. For two positive values of t it meets the axis at two points, minus and "
       "plus the root of t. The two points are farther apart for the larger t.")


@figure("a10-lieh-opening", size=(FULL, 2.1), alt=ALT)
def opening(c):
    for i, (t, name) in enumerate(VALUES):
        X = i * GAP
        c.segment((X - W - 0.2, 0), (X + W + 0.2, 0), color="muted", width=0.5)
        n = 60
        top = 1.5
        w = sqrt(top + t)
        c.curve([(X - w + 2 * w * k / n, (-w + 2 * w * k / n) ** 2 - t) for k in range(n + 1)], color="ink", width=0.9)
        for z in zeros(t):
            c.point((X + z, 0), color="accent", r=2.4)
        if t == 0:
            c.point((X, 0), color="accent", r=4.6, hollow=True)
            c.point((X, 0), color="accent", r=2.4)
        c.label((X, -1.95), name, pos="center")
        c.label((X, -2.55), r"\mathbb{C}[x]/(x^2)" if t == 0 else r"\mathbb{C} \times \mathbb{C}", pos="center")
