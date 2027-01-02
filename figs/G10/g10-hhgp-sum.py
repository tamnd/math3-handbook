"""G10, Chapter 1, fig:hhgp-sum. The sum f + g of two maps (I^2, dI^2) -> (X, x_0), as in eq:hhgp-sum.

The left half s_1 <= 1/2 of the square carries f(2 s_1, s_2), and the right half carries g(2 s_1 - 1, s_2). The
boundary of the square and the middle line s_1 = 1/2 go to x_0. The program checks that the two formulas agree on
the middle line, where both give x_0, by testing them on model maps that vanish on the boundary of the square.
"""

import numpy as np

from mhb.figlib import FULL, figure


def f(s1, s2):
    return np.sin(np.pi * s1) * np.sin(np.pi * s2)


def g(s1, s2):
    return -2 * np.sin(np.pi * s1) ** 2 * np.sin(np.pi * s2)


def total(s1, s2):
    return f(2 * s1, s2) if s1 <= 0.5 else g(2 * s1 - 1, s2)


for s2 in np.linspace(0, 1, 11):
    assert abs(f(2 * 0.5, s2)) < 1e-12 and abs(g(2 * 0.5 - 1, s2)) < 1e-12
    for s1 in (0.0, 1.0):
        assert abs(total(s1, s2)) < 1e-12
for s1 in np.linspace(0, 1, 11):
    assert abs(total(s1, 0.0)) < 1e-12 and abs(total(s1, 1.0)) < 1e-12

LEFT = [(0, 0), (0.5, 0), (0.5, 1), (0, 1)]
RIGHT = [(0.5, 0), (1, 0), (1, 1), (0.5, 1)]

ALT = ("A square with axes s one to the right and s two up. A vertical line at s one equal to one half cuts it into two "
       "tinted halves. The left half carries the label f of two s one, s two, and the right half carries g of two s "
       "one minus one, s two. The label x zero stands at the right edge and above the middle line, since the boundary "
       "and the middle line go to the base point.")


@figure("g10-hhgp-sum", size=(FULL * 0.8, 2.3), alt=ALT)
def plot(c):
    c.region(LEFT, color="series1", k=0.85)
    c.region(RIGHT, color="series2", k=0.85)
    c.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=1.2, closed=True)
    c.segment((0.5, 0), (0.5, 1), color="ink", width=1.2)
    c.label((0.25, 0.5), r"f(2 s_1, s_2)", pos="center", size="footnotesize")
    c.label((0.75, 0.5), r"g(2 s_1 - 1, s_2)", pos="center", size="footnotesize")
    c.label((1.0, 0.5), r"x_0", pos="right", gap=3)
    c.label((0.5, 1.0), r"x_0", pos="above", gap=3)
    for x, t in ((0, "0"), (0.5, r"\tfrac12"), (1, "1")):
        c.tick((x, 0), direction=(0, -1))
        c.label((x, -0.03), t, pos="below", size="footnotesize", gap=5)
    c.label((1.0, 0.0), r"s_1", pos="right", gap=6)
    c.label((0, 1.0), r"s_2", pos="left", gap=4)
    c.view(-0.25, 1.3, -0.25, 1.15)
