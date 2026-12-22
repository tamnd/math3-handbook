"""N9, Chapter 10, fig:pcs-box. Burgers' equation with the data 1 on [0, 1]: a fan, and a shock that meets it at (2, 2).

The program asserts that the shock is continuous at t = 2, that it has the speed x/(2t) after that, and that the amount
of u stays 1.
"""

from math import sqrt

from mhb.figlib import FULL, figure

LO, HI, TOP = -0.8, 3.8, 5.0


def shock(t):
    return 1 + t / 2 if t <= 2 else sqrt(2 * t)


assert shock(2) == 2 == sqrt(2 * 2)
for t in (3.0, 4.5):
    assert abs((shock(t + 1e-6) - shock(t - 1e-6)) / 2e-6 - shock(t) / (2 * t)) < 1e-8
    assert abs(shock(t) ** 2 / (2 * t) - 1) < 1e-12            # the integral of x/t from 0 to the shock
for t in (0.5, 1.5):
    assert abs(t / 2 + (shock(t) - t) - 1) < 1e-12              # the fan and the part with u = 1

ALT = ("The plane with x across and t upward. A thick line starts at x = 1 and goes up and to the right, straight up to the "
       "point (2, 2) and then curved to the left. A shaded region with thin lines from the origin lies on its left. Below "
       "the edge x = t of this region is a triangle with parallel sloped lines. Left of x = 0 and right of the thick line "
       "the thin lines are vertical.")


@figure("n9-pcs-box", size=(FULL * 0.75, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.axes(LO, HI, 0, TOP, xlabel="x", ylabel="t", xticks=[1, 2], yticks=[2], over=0.15, halo=("y2",))
    curve = [(shock(2 + 3 * k / 80), 2 + 3 * k / 80) for k in range(81)]
    c.polygon([(0, 0), *curve, (0, TOP)], fill="series1!14", color="series1", width=0.01)
    for k in range(1, 9):
        s = k / 8                                    # x = s t meets sqrt(2t) at t = 2/s^2
        t = min(TOP, 2 / s ** 2)
        c.segment((0, 0), (s * t, t), color="muted", width=0.5)
    for k in range(1, 5):
        x = k / 5                                    # x + t meets 1 + t/2 at t = 2(1 - x)
        t = 2 * (1 - x)
        c.segment((x, 0), (x + t, t), color="muted", width=0.5)
    for k in range(1, 5):
        c.segment((-0.17 * k, 0), (-0.17 * k, TOP), color="muted", width=0.5)
    for k in range(1, 14):
        x = 1 + 0.2 * k
        t = 2 * (x - 1) if x <= 2 else x * x / 2
        c.segment((x, 0), (x, min(t, TOP)), color="muted", width=0.5)
    c.path([(1, 0), *curve], color="series1", width=1.6)
    c.point((2, 2), r=1.8)
    c.label((0.95, 3.5), "u = \\frac xt", pos="center", size="footnotesize", halo=True)
    c.label((0.93, 0.5), "1", pos="center", size="footnotesize", halo=True)
    c.label((2.9, 1.5), "u = 0", pos="center", size="footnotesize", halo=True)
