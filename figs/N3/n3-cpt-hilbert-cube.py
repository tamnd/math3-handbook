"""N3, Chapter 4, fig:cpt-hilbert-cube.

The Hilbert cube H, the set of the sequences x with 0 <= x_n <= 1/n for each n, as a subset of l^2. The figure draws
the side [0, 1/n] of the cube in the coordinate n as a vertical bar above n, and a point x of H as one dot on each
bar. The sides shrink, and the sum of their squares 1/n^2 is finite, so the cube has small tails.

The method: the point x has x_n = (1/n)(0.5 + 0.4 sin(1.7 n)); the program checks that 0 <= x_n <= 1/n.
"""

import math

from mhb.figlib import FULL, figure

N = 14
XS = [(1 / n) * (0.5 + 0.4 * math.sin(1.7 * n)) for n in range(1, N + 1)]
assert all(0 <= XS[n - 1] <= 1 / n for n in range(1, N + 1))
ALT = ("Fourteen vertical bars stand above the numbers 1 to 14 on a horizontal axis. The first bar has height 1, "
       "the second 1/2, the third 1/3, and so on, so the bars shrink. Each bar carries one dot, the coordinate of "
       "a point x of the Hilbert cube, and the dots are joined by a thin line.")


@figure("n3-cpt-hilbert-cube", size=(FULL, 1.9), alt=ALT)
def cube(c):
    c.view(-1.2, 15.4, -0.25, 1.15)
    sy = 1.0
    c.segment((0, 0), (N + 0.8, 0), color="ink", width=0.6, arrow="->")
    c.label((N + 0.8, 0), "n", pos="right", size="footnotesize")
    for n in range(1, N + 1):
        c.segment((n, 0), (n, sy / n), color="muted", width=2.2)
        c.tick((n, 0), (0, 1), length=2.0)
        if n in (1, 2, 3, 5, 10):
            c.label((n, 0), str(n), pos="below", size="scriptsize")
    pts = [(n, sy * XS[n - 1]) for n in range(1, N + 1)]
    c.path(pts, color="accent", width=0.5)
    for p in pts:
        c.point(p, color="accent", r=1.3)
    c.label((1, sy), "1", pos="left", size="scriptsize")
    c.label((2, sy / 2), r"\tfrac12", pos="right", size="scriptsize")
    c.label((3.2, 0.62), "x_n", pos="right", size="footnotesize", color="accent")
