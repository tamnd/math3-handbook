"""G14, Chapter 12, fig:chgr-norm. The map x = s^2 and the orders of r = s(s-1)^2(s+1)/(s-2) and of its norm."""

from fractions import Fraction

from mhb.figlib import FULL, figure

ORDERS = {0: 1, 1: 2, -1: 1, 2: -1}            # the divisor of r on the s-line
NORM = {0: 1, 1: 3, 4: -1}                     # the divisor of N(r) on the x-line


def r(s):
    return s * (s - 1) ** 2 * (s + 1) / (s - 2)


for k in range(5, 12):                         # N(r) = r(s) r(-s) = -x (1-x)^3 / (4-x)
    s = Fraction(k, 3) + 3
    x = s * s
    assert r(s) * r(-s) == -x * (1 - x) ** 3 / (4 - x)
assert NORM == {x: sum(m for s, m in ORDERS.items() if s * s == x) for x in {s * s for s in ORDERS}}

ALT = ("A parabola x = s squared that opens to the right, over a horizontal axis x. On the curve four points have the "
       "numbers 1 at s = 0, 2 at s = 1, 1 at s = -1 and -1 at s = 2. Dashed lines lead down to the axis, where the "
       "points 0, 1 and 4 have the numbers 1, 3 and -1.")
LOW = -3.1


@figure("g14-chgr-norm", size=(FULL * 0.9, 2.5), aspect="auto", alt=ALT)
def norm(c):
    c.curve([((i / 20) ** 2, i / 20) for i in range(-46, 47)], color="series1", width=1.4)
    c.arrow((-0.6, LOW), (5.8, LOW), color="ink", width=0.7)
    c.label((5.8, LOW), "x", pos="right", size="small")
    c.label((5.29, 2.3), "s", pos="right", color="series1", size="small")
    for x, m in NORM.items():
        top = max(s for s in ORDERS if s * s == x)
        c.helper((x, LOW), (x, top))
        c.point((x, LOW), color="series2", r=2.6)
        c.label((x, LOW), f"{m}", pos="below", color="series2", size="small", gap=6)
        c.label((x, LOW), f"x = {x}", pos="below", size="footnotesize", gap=18)
    for s, m in ORDERS.items():
        c.point((s * s, s), color="series1", r=2.6)
        c.label((s * s, s), f"{m}", pos="above left" if s else "left", color="series1", size="small", gap=5)
