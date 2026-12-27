"""N23, Chapter 7, fig:hygf-members. Six functions F(a, b; c; x) on (-1, 1), from their closed forms.

The program compares each closed form with the hypergeometric series at some points.
"""

import math

from mhb.figlib import FULL, figure


def series(a, b, c, x):
    t, s = 1.0, 0.0
    for n in range(4000):
        s += t
        t *= (a + n) * (b + n) / ((c + n) * (1 + n)) * x
        if abs(t) < 1e-17:
            break
    return s


def agm(a, b):
    while abs(a - b) > 1e-15 * a:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def log(x):
    return 1.0 if abs(x) < 1e-12 else -math.log1p(-x) / x


def arcsin(x):
    r = math.sqrt(abs(x))
    return 1.0 if r < 1e-9 else (math.asin(r) if x > 0 else math.asinh(r)) / r


LEFT = (((1, 0.7, 0.7), lambda x: 1 / (1 - x)), ((1, 1, 2), log), ((0.5, 0.5, 1), lambda x: 1 / agm(1, math.sqrt(1 - x))))
RIGHT = (((0.5, 0.5, 1.5), arcsin), ((-0.5, 0.7, 0.7), lambda x: math.sqrt(1 - x)), ((-2, 3, 1), lambda x: 1 - 6 * x + 6 * x * x))
for _par, _f in LEFT + RIGHT:
    for _x in (-0.95, -0.4, 0.3, 0.9):
        assert abs(series(*_par, _x) - _f(_x)) < 1e-11
assert abs(arcsin(1) - math.pi / 2) < 1e-15

ALT = ("Two panels over the interval from -1 to 1. All curves pass through the point (0, 1). Left: three increasing "
       "curves. The curve of (1, b; b) is the steepest and leaves the picture at the top near x = 0.7. The second one "
       "leaves it near x = 1, and the third one goes up to about 3.25 close to x = 1. Right: a slowly increasing curve "
       "ends at 1.57, a decreasing curve ends at 0, and a parabola goes below 0 in the middle and ends at 1.")


@figure("n23-hygf-members", size=(FULL, 2.6), aspect="auto", alt=ALT, panels=2, share=False)
def members(left, right):
    xs = [1 - 2 * (1 - 0.989 * j / 160) ** 2 for j in range(161)]
    for c, at in ((left, "below right"), (right, "above right")):
        c.axes(-1, 1, -0.6, 3.5, xlabel="", ylabel="", xticks=[-1, -0.5, 0.5, 1], yticks=[1, 2, 3], over=0.1, zero="",
               bare=("y1",))
        c.label((1.1, 0), "x", pos="above", gap=3)
        c.label((0, 1), "1", pos=at, size="footnotesize", gap=5)
        c.segment((1, 0), (1, 3.5), color="muted", width=0.5, dash="dashed")
    for (_, f), col, name, y in zip(LEFT, ("series1", "series2", "series3"),
                                    ("(1, b; b)", "(1, 1; 2)", r"(\frac12, \frac12; 1)"), (0.42, 0.68, 0.97)):
        left.curve([(x, f(x)) for x in xs if f(x) <= 3.5], color=col, width=1.3)
        left.label((-1, y), name, pos="left", size="scriptsize", color=col, gap=3)
    for (_, f), col in zip(RIGHT, ("series1", "series2", "series3")):
        right.curve([(x, f(x)) for x in xs if f(x) <= 3.5] + [(1, f(1))], color=col, width=1.3)
    right.label((0.55, arcsin(0.55)), r"(\frac12, \frac12; \frac32)", pos="above", size="scriptsize", color="series1", gap=4)
    right.label((-0.75, math.sqrt(1.75)), r"(-\frac12, b; b)", pos="above", size="scriptsize", color="series2", gap=4)
    right.label((-0.27, 1 + 1.62 + 6 * 0.0729), "(-2, 3; 1)", pos="left", size="scriptsize", color="series3", gap=5)
