"""G16, Chapter 8, fig:cntc-torus. The planes of cos(2 pi k z) dx + sin(2 pi k z) dy along the circle of z.

Each plane contains the direction of z, so from there it is a line in the plane of x and y. The program asserts that
the line is in the kernel, that the arrow has the value 1, and that it is orthogonal to the line.
"""

import math

import numpy as np

from mhb.figlib import figure, style

N, STEP = 12, 0.85

ALT = ("Two rows of thirteen short lines on a horizontal axis from z = 0 to z = 1. Each line has an arrow orthogonal "
       "to it. In the upper row the arrow points to the right at the start and makes one full turn counterclockwise. "
       "In the lower row it makes two full turns.")


@figure("g16-cntc-torus", size=(5.0, 2.3), panels=2, cols=1, alt=ALT)
def draw(*rows):
    for k, c in enumerate(rows, 1):
        c.segment((-0.45, 0), (N * STEP + 0.6, 0), color="light", width=style.AXIS)
        for j in range(N + 1):
            a = 2 * math.pi * k * j / N
            form = np.array([math.cos(a), math.sin(a)])
            line, reeb = np.array([-math.sin(a), math.cos(a)]), np.array([math.cos(a), math.sin(a)])
            assert abs(form @ line) < 1e-12 and math.isclose(form @ reeb, 1) and abs(line @ reeb) < 1e-12
            m = np.array([j * STEP, 0])
            c.segment(m - 0.36 * line, m + 0.36 * line, color="series1", width=1.6)
            c.arrow(m, m + 0.5 * reeb, color="series2", width=0.8)
        c.label((0, -0.42), "z = 0", pos="below")
        c.label((N * STEP, -0.42), "z = 1", pos="below")
        c.view(-0.6, N * STEP + 0.65, -0.8, 0.55)
        c.caption = f"$k = {k}$"
