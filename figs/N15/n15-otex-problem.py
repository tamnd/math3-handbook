"""N15, Chapter 12, fig:otex-problem. An open set, its slice and the values that we look for.

The program computes the ends of the slice from the boundary curve and checks that the curve meets the slice twice and
stays between the two lines at the distance R.
"""

import numpy as np

from mhb.figlib import WIDE, figure

R = 1.5


def boundary(t):
    r = 1.9 + 0.35 * np.cos(2 * t + 0.4) + 0.25 * np.sin(3 * t)
    return np.stack([1.25 * r * np.cos(t), 0.72 * r * np.sin(t) + 0.1], axis=-1)


T = np.linspace(0, 2 * np.pi, 361)
B = boundary(T)
assert B[:, 1].max() < R and B[:, 1].min() > -R


def zero(lo, hi):
    f = lambda t: boundary(t)[1]  # noqa: E731
    assert f(lo) * f(hi) < 0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return boundary(lo)[0]


assert np.count_nonzero(np.diff(np.sign(B[:, 1]))) == 2
RIGHT, LEFT = zero(-1.0, 1.0), zero(np.pi - 1, np.pi + 1)
assert LEFT < -1.5 and RIGHT > 1.5

ALT = ("An open set in the plane, shaded, with a horizontal axis for z' and a vertical direction for z_n. Two dashed "
       "horizontal lines at the heights R and minus R lie above and below the set. The part of the axis inside the set is a "
       "thick segment with hollow ends. A label says that f is given on the segment, and a question mark stands for the "
       "values of F in the rest of the set.")


@figure("n15-otex-problem", size=(WIDE, 2.4), alt=ALT)
def problem(a):
    a.view(-4.6, 4.9, -1.95, 2.35)
    a.region(B, k=0.85, edge="ink", width=0.9)
    a.path([(-3.6, 0), (3.9, 0)], color="ink", width=0.5, arrow="->", layer=1.5)
    a.path([(-3.3, -1.75), (-3.3, 1.95)], color="ink", width=0.5, arrow="->")
    a.label((3.9, 0), "z'", pos="right", gap=2)
    a.label((-3.3, 1.95), "z_n", pos="above", gap=2)
    for y, t in ((R, "R"), (-R, "-R")):
        a.path([(-3.3, y), (3.7, y)], color="muted", width=0.5, dash="dashed")
        a.label((-3.3, y), t, pos="left", size="footnotesize", gap=3)
    a.path([(LEFT, 0), (RIGHT, 0)], color="accent", width=2.2)
    a.point((LEFT, 0), hollow=True, r=2.2, color="accent")
    a.point((RIGHT, 0), hollow=True, r=2.2, color="accent")
    a.label((0.1, 0), r"f \text{ on } \Omega'", pos="below", color="accent", gap=4)
    a.label((0.1, 0.62), r"F = \, ?", pos="center")
    a.label((1.75, 0.62), r"\Omega", pos="center")
