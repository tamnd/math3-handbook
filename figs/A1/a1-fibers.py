"""A1, Chapter 6, fig:fibers. The solution sets of T(x, y) = x + 2y = w for w = -2, ..., 3.

The kernel, the line x + 2y = 0, is drawn bold in the accent; the other solution sets are the kernel moved by the
solution v0 = (w, 0), marked on the x-axis. The method: the program draws each line through (w, 0) in the direction
(-2, 1) of the kernel and checks that T is w on it.
"""

import numpy as np

from mhb.figlib import figure, style

D = np.array([-2.0, 1.0])                     # the direction of the kernel
WS = range(-2, 4)
for w in WS:
    for t in (-1.0, 0.5, 2.0):
        x, y = np.array([w, 0.0]) + t * D
        assert x + 2 * y == w
WINDOW = (-3.4, 3.6, -1.9, 2.1)


ALT = ("Axes x and y with six parallel lines sloping down to the right, crossing the x axis at dots at minus 2, "
       "minus 1, 0, 1, 2 and 3. The bold line through the origin is labelled ker T; the line through 3 is labelled "
       "w = 3.")


@figure("a1-fibers", size=(3.2, 2.0), alt=ALT)
def fibers(c):
    c.view(*WINDOW)
    c.axes(-3.2, 3.2, -1.7, 1.7, xlabel="", xticks=list(WS), yticks=(), zero="")
    c.label((3.2 + 0.35, 0), "x", pos="above left", gap=2)   # above the axis, clear of the line w = 3
    for w in WS:
        p = np.array([w, 0.0])
        if w == 0:
            c.line(p, p + D, color="accent", width=style.CURVE)
        else:
            c.line(p, p + D, color="muted", width=style.VECTOR)
        c.point(p, color="accent" if w == 0 else "ink")
    # each name sits on its own line, on a halo
    c.label((-3.0, 1.5), r"\ker T", pos="center", color="accent", halo=True)
    c.label((3.0, 0.0) + 0.55 * D, r"w = 3", pos="center", size="footnotesize", halo=True)
