"""C23, Chapter 4, fig:sirm-final. The final size z, the root in (0, 1) of eq:sirm-final-size 1 - z = e^(-R0 z),
against R0, with the threshold 1 - 1/R0 dashed. Below R0 = 1 the final size is 0 (prop:sirm-final-equation).

The program checks the table of sec:sirm-final-size and finds where the overshoot z - (1 - 1/R0) is largest.
"""

import math

from mhb.figlib import figure


def z_of(r0):
    if r0 <= 1:
        return 0.0
    z = 1.0
    for _ in range(1000000):
        nz = 1 - math.exp(-r0 * z)
        if z - nz < 1e-15:
            return nz
        z = nz
    return z


TABLE = ((1.2, 0.3137, 0.1470), (1.5, 0.5828, 0.2495), (2, 0.7968, 0.2968), (2.5, 0.8926, 0.2926),
         (3, 0.9405, 0.2738), (4, 0.9802, 0.2302))
for r0, zv, ov in TABLE:
    assert abs(z_of(r0) - zv) < 5e-5 and abs(z_of(r0) - 1 + 1 / r0 - ov) < 5e-5, r0
GRID = [1 + k / 1000 for k in range(1, 4001)]
RBEST = max(GRID, key=lambda r: z_of(r) - 1 + 1 / r)
assert 1.9 < RBEST < 2.3, RBEST
PTS = [(0, 0), (1, 0)] + [(r, z_of(r)) for r in GRID[::20]]

ALT = ("R0 from 0 to 5 across, final size from 0 to 1 up. The solid curve is 0 up to R0 = 1, then rises steeply to "
       "0.80 at R0 = 2 and to 0.99 at R0 = 5. The dashed curve 1 - 1/R0 starts at 0 at R0 = 1 and rises more slowly "
       "to 0.8 at R0 = 5. The gap between them is largest near R0 = 2.")


@figure("c23-sirm-final", size=(0.7 * 5.3, 2.2), aspect="auto", alt=ALT)
def final(c):
    c.axes(0, 5.2, 0, 1.1, xlabel="R_0", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.5, 1], over=0.08)
    c.curve([(r, 1 - 1 / r) for r in GRID[::20]], color="muted", dash="dashed")
    c.polyline(PTS[:2], color="series1")
    c.curve(PTS[1:], color="series1")
    c.label((3, z_of(3)), "z", pos="above left", size="footnotesize", color="series1")
    c.label((4, 0.75), "1 - 1/R_0", pos="below right", size="footnotesize", color="muted")
