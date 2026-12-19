"""N10, Chapter 12, fig:apm-standard. Phase portraits of the standard map at K = 0.5, 0.97 and 2.

As in fig:apm-opening (apmkit.portrait): 20 orbits of 800 steps started on theta = 0 and theta = pi, of which those
with a slowly growing tangent vector (the mean log stretch per step below 0.02) are drawn dark, on a grid of 90 by 90
cells, and the light cells are visited by the orbit of (0.001, 0.001) for 100000 steps. The program checks the counts
of regular orbits, 19, 11 and 9, and the share of the cells in the chaotic zone: under 0.05 at K = 0.5, over 0.5 at
K = 2.
"""

import math

from apmkit import TWO_PI, portrait
from chaokit import draw_cells

from mhb.figlib import FULL, figure, style

N = 90
KS = (0.5, 0.97, 2.0)
DATA = [portrait(K, 20, 800, N) for K in KS]
assert [d[2] for d in DATA] == [19, 11, 9]
SHARE = [len(d[1]) / N ** 2 for d in DATA]
assert SHARE[0] < 0.05 and SHARE[2] > 0.5

ALT = ("Three squares [0, 2 pi] by [0, 2 pi]. At K = 0.5 dark closed loops surround (pi, 0), and dark wavy lines run "
       "across, with a thin light band through (0, 0). At K = 0.97 the loops and a few wavy lines remain, and wide "
       "light zones lie between them. At K = 2 a light zone fills most of the square, around one island of dark "
       "loops about (pi, 0) and a few small ones.")


@figure("n10-apm-standard", size=(FULL, 1.95), panels=3, share=False, aspect="equal", alt=ALT)
def standard(*cs):
    for c, K, (reg, sea, _) in zip(cs, KS, DATA):
        c.view(-0.9, TWO_PI + 0.3, -0.9, TWO_PI + 0.3)
        draw_cells(c, sea, 0, TWO_PI, 0, TWO_PI, N, N, color="ink", k=0.8)
        draw_cells(c, reg, 0, TWO_PI, 0, TWO_PI, N, N, color="ink", k=0.25)
        c.path([(0, 0), (TWO_PI, 0), (TWO_PI, TWO_PI), (0, TWO_PI)], color="muted", closed=True, width=style.AXIS)
        for t, s in ((0, "0"), (TWO_PI, r"2\pi")):
            c.label((t, 0), s, pos="below", size="footnotesize")
            c.label((0, t), s, pos="left", size="footnotesize")
        c.label((math.pi, -0.15), r"\theta", pos="below", size="footnotesize")
        c.label((-0.15, math.pi), "r", pos="left", size="footnotesize")
        c.caption = f"$K = {K:g}$"
