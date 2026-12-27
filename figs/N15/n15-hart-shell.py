"""N15, Chapter 2, fig:hart-shell. A shell and three thin Hartogs figures that fill the hole step by step.

A figure over the interval (x0, x1) of |z| has the heights b < |w| < top. The program checks that its upper part lies in
the shell, and that its full strip lies in the shell or in the part that the figure before has filled.
"""

import numpy as np

from mhb.figlib import WIDE, figure

r, R = 1.0, 2.0
STEPS = [(0.80, 1.20, 1.05), (0.50, 0.90, 0.82), (0.15, 0.62, 0.52)]   # x0, x1, start of the full strip
FIGS = []
filled = r
for x0, x1, xs in STEPS:
    b, top = np.sqrt(r ** 2 - x0 ** 2) + 0.03, np.sqrt(R ** 2 - x1 ** 2) - 0.03
    x, y = np.meshgrid(np.linspace(x0, x1, 40), np.linspace(b, top, 40))
    n = np.hypot(x, y)
    assert np.all((n > r) & (n < R))
    assert filled <= xs < x1 and b < top
    FIGS.append((x0, x1, xs, b, top))
    filled = x0

ALT = ("Axes |z| and |w|. A quarter of a ring between the radii r and R is filled with a light color. Three narrow "
       "L-shaped figures are darker. Each has a thin leg down to the axis at its right side and a wider part above. The "
       "right one lies in the ring. The legs of the other two go down through the quarter disc in the middle, which is "
       "the hole.")


@figure("n15-hart-shell", size=(WIDE * 0.75, 2.7), alt=ALT)
def shell(c):
    c.view(-0.3, 2.45, -0.3, 2.4)
    t = np.linspace(0, np.pi / 2, 80)
    q = np.column_stack([np.cos(t), np.sin(t)])
    c.region([*map(tuple, R * q), *map(tuple, r * q[::-1])], k=0.86)
    c.path(R * q, color="accent", width=0.9)
    c.path(r * q, color="accent", width=0.9)
    for x0, x1, xs, b, top in FIGS:
        c.path([(xs, 0), (x1, 0), (x1, top), (x0, top), (x0, b), (xs, b)], closed=True, color="ink", width=0.7,
               fill="accent!55", opacity=0.8)
    c.axes(0, 2.1, 0, 2.1, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(), yticks=(), zero="",
           over=0.12)
    c.label((r, 0), "r", pos="below", size="footnotesize")
    c.label((R, 0), "R", pos="below", size="footnotesize")
    c.label((0, r), "r", pos="left", size="footnotesize")
    c.label((0, R), "R", pos="left", size="footnotesize")
