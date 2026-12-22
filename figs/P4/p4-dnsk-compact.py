"""P4, Chapter 13, fig:dnsk-compact. Four paths with one common modulus, and tents without one.

The program checks on a grid that each path of panel a has |x(s) - x(t)| <= sqrt(|s - t|).
"""

import math

from mhb.figlib import FULL, figure

PATHS = [
    lambda t: math.sqrt(t),
    lambda t: math.sqrt(0.35) - math.sqrt(abs(t - 0.35)),
    lambda t: 0.15 * math.sin(20 * t),
    lambda t: -0.8 * math.sqrt(t) if t < 0.25 else -0.4 + 0.5 * (t - 0.25),
]
GRID = [k / 400 for k in range(401)]
for x in PATHS:
    v = [x(t) for t in GRID]
    assert v[0] == 0
    assert all(abs(v[i] - v[j]) <= math.sqrt(GRID[i] - GRID[j]) + 1e-12 for i in range(401) for j in range(i))

ALT = ("Two panels. In panel a a grey region opens to the right from the origin, bounded by the two branches of a "
       "parabola. Four curves from the origin stay in it, and one of them is the upper boundary. In panel b four tents "
       "of the same height 1 start at 0. They become narrower and move to the left.")


@figure("p4-dnsk-compact", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def compact(a, b):
    root = [((k / 60) ** 2, k / 60) for k in range(61)]
    a.region(root + [(x, -y) for x, y in reversed(root)], color="muted", k=0.35)
    a.axes(0, 1, -1.05, 1.05, xlabel="t", ylabel="x(t)", xticks=[1], yticks=[-1, 1], over=0.14, zero="", bare="x1")
    a.label((1, 0), "1", pos="above right", size="footnotesize")
    for i, x in enumerate(PATHS, start=1):
        a.curve([((k / 150) ** 2, x((k / 150) ** 2)) for k in range(151)], color=f"series{i}", width=1.0)
    b.axes(0, 1, 0, 1.15, xlabel="t", ylabel="x_n(t)", xticks=[1], yticks=[1], over=0.08)
    for i, n in enumerate((2, 4, 8, 16), start=1):
        b.path([(0, 0), (1 / n, 1), (2 / n, 0)], color=f"series{i}", width=1.0)
        b.label((1 / n, 1), str(n), pos="above", size="footnotesize", color=f"series{i}")
