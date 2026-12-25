"""N13, Chapter 2, fig:hip-marcinkiewicz. The cut of f(x) = x^(-1/2) on (0, 6) at the height A = 1.

g = f where f > 1, that is, on (0, 1), and h = f where f <= 1, on [1, 6). The integral of g is 2, which a midpoint
sum checks after the substitution x = u^2.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return x ** -0.5


N = 1000
assert abs(sum(f(((k + 0.5) / N) ** 2) * 2 * (k + 0.5) / N / N for k in range(N)) - 2) < 1e-9
assert f(1) == 1 and all(f(k / 100) > 1 for k in range(1, 100)) and all(f(1 + k / 100) <= 1 for k in range(500))
TOP = 3.0
XS = [TOP ** -2 + (6 - TOP ** -2) * (k / 400) ** 2 for k in range(401)]

ALT = ("Two panels with the function x^(-1/2) on (0, 6) and the height A = 1. Left: the part g is the graph over "
       "(0, 1), above the height 1, with the area under it shaded, and 0 after 1. Right: the part h is 0 on (0, 1) and "
       "the graph over [1, 6), below the height 1, with the area under it shaded.")


@figure("n13-hip-marcinkiewicz", size=(FULL * 0.95, 2.1), panels=2, share=True, aspect="auto", alt=ALT)
def cut(left, right):
    for c, part in ((left, "g"), (right, "h")):
        c.axes(0, 6, 0, TOP, xlabel="x", ylabel="", xticks=[1, 6], yticks=[1], yticklabels=["A"], over=0.3)
        pts = [(x, f(x)) for x in XS]
        big, small = [q for q in pts if q[0] < 1] + [(1, 1)], [(1, 1)] + [q for q in pts if q[0] > 1]
        mine, other = (big, small) if part == "g" else (small, big)
        start = [(0, 0), (0, TOP)] if part == "g" else [(1, 0)]
        c.region(start + mine + [(mine[-1][0], 0)], color="accent")
        c.segment((0, 1), (6, 1), color="muted", width=0.6, dash="dashed")
        c.curve(other, color="light", width=0.9)
        c.curve(mine, color="accent", width=1.4)
    left.segment((1, 0), (6, 0), color="accent", width=1.4)
    right.segment((0, 0), (1, 0), color="accent", width=1.4)
    left.label((0.6, f(0.6)), "g", pos="above right", color="accent")
    right.label((3, f(3)), "h", pos="above right", color="accent", gap=1)
    left.caption = "the large part $g$"
    right.caption = "the small part $h$"
