"""G5, Chapter 5, fig:cw-klein-cut. The Klein bottle cut into two Mobius bands.

(a) The unit square with the word a b a b^{-1} read counterclockwise from (0, 0): the arrows of b both point up, so
(0, y) is glued to (1, y), and the arrow of a points right at the bottom and left at the top, so (x, 0) is glued to
(1 - x, 1). The dashed lines are x = 1/4 and x = 3/4. (b) The middle strip, whose ends carry a with opposite arrows.
(c) The two outer strips joined along b, in the coordinate t = x or t = x - 1. The program checks that both gluings
of ends reverse the strip, which makes each strip a Mobius band.
"""

import numpy as np

from mhb.figlib import FULL, figure


def glue(x):
    return 1 - x


def t_of(x):
    return x if x <= 0.25 else x - 1


for x in np.linspace(0.25, 0.75, 11):
    assert 0.25 - 1e-12 <= glue(x) <= 0.75 + 1e-12 and abs(glue(x) - 0.5 + (x - 0.5)) < 1e-12
for x in list(np.linspace(0, 0.25, 6)) + list(np.linspace(0.75, 1, 6))[1:]:
    if 0 < x < 1:
        assert abs(t_of(glue(x)) + t_of(x)) < 1e-12        # (t, 0) is glued to (-t, 1)

ALT = ("Three pictures. A square with arrows a at the bottom pointing right, a at the top pointing left, and b on both "
       "sides pointing up, cut by two dashed vertical lines at one quarter and three quarters. The middle strip, with "
       "arrows a pointing right at the bottom and left at the top. The two outer strips put together along b, again "
       "with a pointing right at the bottom and left at the top.")


def mark(c, p, q, x, pos):
    p, q = np.array(p, float), np.array(q, float)
    c.arrow(p + 0.42 * (q - p), p + 0.58 * (q - p), width=0.9)
    if x:
        c.label((p + q) / 2, x, pos=pos, size="footnotesize")


@figure("g5-cw-klein-cut", size=(FULL * 0.85, 1.6), panels=3, ratios=(1.4, 0.8, 0.8), alt=ALT)
def plot(a, b, c):
    a.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent")
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], width=0.8)
    mark(a, (0, 0), (1, 0), "a", "below")
    mark(a, (1, 1), (0, 1), "a", "above")
    mark(a, (1, 0), (1, 1), "b", "right")
    mark(a, (0, 0), (0, 1), "b", "left")
    for x0 in (0.25, 0.75):
        a.segment((x0, 0), (x0, 1), color="ink", width=0.7, dash="dashed")
    a.label((0.25, 0), r"\tfrac14", pos="below", size="scriptsize")
    a.label((0.75, 0), r"\tfrac34", pos="below", size="scriptsize")

    for cv, x0, x1 in ((b, 0.25, 0.75), (c, -0.25, 0.25)):
        cv.region([(x0, 0), (x1, 0), (x1, 1), (x0, 1)], color="accent")
        cv.segment((x0, 0), (x1, 0), width=0.8)
        cv.segment((x0, 1), (x1, 1), width=0.8)
        cv.segment((x0, 0), (x0, 1), width=0.7, dash="dashed")
        cv.segment((x1, 0), (x1, 1), width=0.7, dash="dashed")
        if cv is b:
            mark(cv, (x0, 0), (x1, 0), "a", "below")
            mark(cv, (x1, 1), (x0, 1), "a", "above")
    for y0, s in ((0, 1), (1, -1)):
        for u0, u1 in ((-0.25, 0), (0, 0.25)):
            p, q = (u0, y0), (u1, y0)
            if s == -1:
                p, q = q, p
            mark(c, p, q, "", "below")
    c.label((0, 0), "a", pos="below", size="footnotesize")
    c.label((0, 1), "a", pos="above", size="footnotesize")
    c.segment((0, 0), (0, 1), color="muted", width=0.6)
    c.arrow((0, 0.42), (0, 0.58), color="muted", width=0.9)
    c.label((0, 0.5), "b", pos="right", size="footnotesize")
    c.view(-0.42, 0.42, -0.25, 1.25)
