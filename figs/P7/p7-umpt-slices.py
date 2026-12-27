"""P7, Chapter 4, fig:umpt-slices. The one-sided test with the size 0.05 for two Poisson counts in the plane of the first
count U and the sum T. For each t the program finds the cut and the chance at the cut from the binomial law with 1/2.
"""

import math

from mhb.figlib import WIDE, figure

TOP = 34


def cut(t):
    """The cut c and the chance of a rejection at c: reject for u < c."""
    below = 0.0
    for u in range(t + 1):
        p = math.comb(t, u) / 2 ** t
        if below + p > 0.05:
            return u, (0.05 - below) / p
        below += p


CUTS = {t: cut(t) for t in range(1, TOP + 1)}
assert CUTS[32][0] == 11 and abs(CUTS[32][1] - 0.830) < 5e-4
assert all(CUTS[t][0] == 0 for t in range(1, 5)) and CUTS[5][0] == 1

ALT = ("A plane with the first count U to the right and the sum T upward. In each row T = t the points from 0 up to a cut are "
       "filled, and the next point is a ring. The cut moves to the right when t grows: from 0 for t up to 4 to 11 for "
       "t = 32. An open square marks the point U = 10, T = 32, which is filled.")


@figure("p7-umpt-slices", size=(WIDE, 2.9), aspect="auto", alt=ALT)
def slices(c):
    c.axes(0, 17, 0, TOP + 1, xlabel="U", ylabel="T", xticks=[5, 10, 15], yticks=[10, 20, 32], over=0.7)
    c.segment((0, 0), (17, 17), color="muted", width=0.5, dash="dotted")
    c.scatter([(u, t) for t, (k, _) in CUTS.items() for u in range(k)], color="accent", r=1.15)
    for t, (k, _) in CUTS.items():
        c.point((k, t), color="ink", hollow=True, r=1.15)
    c.polygon([(9.8, 31.36), (10.2, 31.36), (10.2, 32.64), (9.8, 32.64)], color="ink", width=0.9)
    c.label((12.2, 17 * 12.2 / 17), "U = T", pos="below right", color="muted", size="footnotesize")
