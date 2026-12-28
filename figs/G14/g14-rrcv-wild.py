"""G14, Chapter 6, fig:rrcv-wild. Two maps of degree 3 with e = 3, a tame one and a wild one.

Left: u = t^3 with 3 != 0. Right: p = 3 and y^3 - y = x near infinity, with u = 1/x and t = 1/y, so that
u = t^3/(1 - t^2). The length of the differentials is the order of du/dt at t = 0.
"""

import numpy as np

from mhb.figlib import FULL, figure

N = 14


def order(u, p):
    """The order of the derivative of the power series u, with the coefficients modulo p."""
    d = [(k * u[k]) % p for k in range(1, len(u))]
    return next(k for k, a in enumerate(d) if a)


TAME = [0] * N
TAME[3] = 1
WILD = [1 if k >= 3 and k % 2 == 1 else 0 for k in range(N)]          # t^3 (1 + t^2 + t^4 + ...)
assert [sum(WILD[k - j] * a for j, a in ((0, 1), (2, -1)) if k >= j) for k in range(N)] == TAME
L1, L2 = order(TAME, 5), order(WILD, 3)
assert (L1, L2) == (2, 4) and L2 == (3 - 1) * (1 + 1)
S = 7.2

ALT = ("Two pictures side by side. In each three strands of a curve come together in one point P over a point Q of a line. "
       "Above the left point P are two squares, for the length 2 of the tame case u = t^3. Above the right point P are "
       "four squares, for the length 4 of the wild case.")


@figure("g14-rrcv-wild", size=(FULL, 2.75), alt=ALT)
def wild(c):
    w = np.concatenate([-np.linspace(1, 0, 41) ** 3, np.linspace(0, 1, 41)[1:] ** 3])
    for k, (n, top, form) in enumerate(((L1, r"u = t^3,\quad 3 \neq 0", r"du = 3t^2\,dt"),
                                        (L2, r"u = \frac{t^3}{1 - t^2},\quad p = 3",
                                         r"du = \frac{2t^4}{(1 - t^2)^2}\,dt"))):
        m = k * S
        for s, col in ((1, "series1"), (0, "series2"), (-1, "series3")):
            c.polyline([(m + 2.4 * a, 0.95 * s * abs(a) ** (1 / 3)) for a in w], color=col, width=1.3)
        c.point((m, 0), color="ink", r=2.8)
        c.label((m + 0.62, -0.31), "P", pos="center", size="small")
        c.segment((m - 2.4, -1.75), (m + 2.4, -1.75), color="ink", width=1.3)
        c.point((m, -1.75), color="ink", r=2.8)
        c.label((m, -1.85), "Q", pos="below", size="small")
        c.arrow((m - 1.6, -1.05), (m - 1.6, -1.65), width=0.8)
        for j in range(n):
            x0 = m + 0.42 * (j - n / 2)
            c.polygon([(x0, 1.15), (x0 + 0.42, 1.15), (x0 + 0.42, 1.57), (x0, 1.57)], color="ink", width=0.8, fill="light")
        c.text((m + 0.42 * n / 2 + 0.1, 1.36), f"length {n}", pos="right", size="small")
        c.label((m, -2.4), top, pos="below", size="small")
        c.label((m, -3.15), form, pos="below", size="small")
