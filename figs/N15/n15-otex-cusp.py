"""N15, Chapter 12, fig:otex-cusp. The integral of |z^2 - w^3|^(-c) over k shells, divided by the first one.

The program checks the factor 2^(-(10 - 6c)) of one shell with the change of volume and of f under the scaling.
"""

import numpy as np

from mhb.figlib import WIDE, figure

s = 0.5
z, w = 0.3 + 0.4j, -0.2 + 0.7j
assert np.isclose((s ** 3 * z) ** 2 - (s ** 2 * w) ** 3, s ** 6 * (z ** 2 - w ** 3))
K = np.arange(1, 7)


def ratio(c, k):
    factor = (s ** 3) ** 2 * (s ** 2) ** 2 * s ** (-6 * c)
    assert np.isclose(factor, 2 ** (-(10 - 6 * c)))
    return sum(factor ** j for j in range(k))


ROWS = {c: np.array([ratio(c, k) for k in K]) for c in (1, 5 / 3, 1.8)}
assert np.allclose(ROWS[5 / 3], K) and ROWS[1].max() < 1 / (1 - 2 ** -4) and np.isclose(ROWS[1.8][3], 11.05, atol=0.01)

ALT = ("A chart with the number k of shells from 1 to 6 across and the ratio from 0 to 12 upward. All three rows of points "
       "start at 1. The points for c = 1 stay just above 1. The points for c = 5/3 lie on a straight line with the "
       "height k. The points for c = 1.8 go up faster and faster and reach about 11 at k = 4.")


@figure("n15-otex-cusp", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def draw(a):
    a.view(-0.7, 8.4, -1.7, 13.4)
    a.axes(0, 6.3, 0, 12, xlabel="", ylabel="", xticks=(1, 2, 3, 4, 5, 6), yticks=(1, 4, 8, 12), over=0.3)
    a.label((6.6, 0), "k", pos="right", gap=2)
    for c, lab, col, dash in ((1.8, "c = 1.8", "accent", "solid"), (5 / 3, r"c = \frac53", "ink", "solid"),
                              (1, "c = 1", "ink", "dashed")):
        y = ROWS[c]
        keep = y < 12
        p = np.column_stack([K[keep], y[keep]])
        a.path(p, color=col, width=0.8, dash=dash)
        for q in p:
            a.point(q, color=col, r=1.9)
        a.label(p[-1], lab, pos="right", size="footnotesize", color=col, gap=6)
