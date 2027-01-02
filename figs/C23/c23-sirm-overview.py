"""C23, Chapter 4, fig:sirm-overview (the figure of the chapter index). The final size against R0 in [1, 5] for
three towns with the same R0: equal people (the root of 1 - z = e^(-R0 z), eq:sirm-final-size), the two halves
with the activities 2 and 1 of ex:sirm-two-groups (K scaled to rho(K) = R0), and a gamma law of susceptibility
with variance 1 (cor:sirm-gamma), whose final size is 1 - 1/R0.

The program checks the numbers 0.8926 and 0.82345 of sec:sirm-groups for R0 = 2.5.
"""

import math

from mhb.figlib import figure


def equal(r0):
    z = 1.0
    for _ in range(1000000):
        nz = 1 - math.exp(-r0 * z)
        if z - nz < 1e-15:
            return nz
        z = nz
    return z


def halves(r0):
    """Mean final size for K_ij = c a_i a_j pi_j with a = (2, 1), pi = (1/2, 1/2) and c = R0/2.5: z_i =
    1 - exp(-a_i theta), where theta = c (2 z_1 + z_2)/2. The iteration from theta = 1.5 c decreases."""
    c = r0 / 2.5
    th = 1.5 * c
    for _ in range(1000000):
        nth = c * ((1 - math.exp(-2 * th)) + 0.5 * (1 - math.exp(-th)))
        if th - nth < 1e-15:
            break
        th = nth
    return 0.5 * (1 - math.exp(-2 * th)) + 0.5 * (1 - math.exp(-th))


assert abs(equal(2.5) - 0.8926) < 5e-5
assert abs(halves(2.5) - 0.82345) < 5e-6
assert abs((1 - 0.6) ** 1 * (1 + 2.5 * 0.6) - 1) < 1e-12
GRID = [1 + k / 100 for k in range(1, 401)]
for r in GRID:
    assert 1 - 1 / r < halves(r) < equal(r), r

ALT = ("R0 from 1 to 5 across, final size from 0 to 1 up. Three curves start at 0 at R0 = 1 and rise. The top curve, "
       "for equal people, reaches 0.99 at R0 = 5. The middle curve, for two groups of different activity, reaches "
       "0.97. The dashed bottom curve, for a gamma law of susceptibility, reaches 0.8.")


@figure("c23-sirm-overview", size=(0.7 * 5.3, 2.2), aspect="auto", alt=ALT)
def overview(c):
    c.axes(1, 5.2, 0, 1.1, xlabel="R_0", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.5, 1], over=0.08)
    c.curve([(1, 0)] + [(r, equal(r)) for r in GRID[::4]], color="series1")
    c.curve([(1, 0)] + [(r, halves(r)) for r in GRID[::4]], color="series2")
    c.curve([(r, 1 - 1 / r) for r in [1] + GRID[::4]], color="muted", dash="dashed")
    c.text((2.2, equal(2.2)), "equal people", pos="above left", size="footnotesize", color="series1")
    c.text((3.6, halves(3.6)), "two groups", pos="below right", size="footnotesize", color="series2")
    c.text((3.6, 1 - 1 / 3.6), "gamma law, $v = 1$", pos="below right", size="footnotesize", color="muted")
