"""T8, Chapter 8, fig:drot-degrees. Four rectangles with width log q_h and height d_h of nearly equal area.

The widths 1, 1.9, 3.7 and 7 are an example. The program takes d_1 = 24 and d_h = ceil(d_1 log q_1 / log q_h) as in the proof
and checks that the areas lie between d_1 log q_1 and (1 + eta) d_1 log q_1 for eta = 1/6.
"""

from fractions import Fraction as F
from math import ceil

from mhb.figlib import figure, tint

L = [F(1), F(19, 10), F(37, 10), F(7)]
D1, ETA = 24, F(1, 6)
DEG = [ceil(D1 * L[0] / x) for x in L]
assert DEG == [24, 13, 7, 4]
assert all(D1 <= d * x <= (1 + ETA) * D1 for d, x in zip(DEG, L)) and DEG[3] * L[3] == (1 + ETA) * D1

ALT = ("Four shaded rectangles on a common base line, from left to right wider and lower. The widths are log q_1 to log q_4, the "
       "heights d_1 to d_4: a narrow tall one, two between, and a wide low one. A dashed rectangle of the width log q_1 stands "
       "around the first one and is a sixth higher.")


@figure("t8-drot-degrees", size=(5.0, 2.7), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.6, 19.2, -4.2, 30)
    x = 0.0
    for h in range(4):
        w, d = float(L[h]), DEG[h]
        c.polygon([(x, 0), (x + w, 0), (x + w, d), (x, d)], fill=tint("series1", 0.6), color="series1", width=0.8)
        if h == 0:
            t = float((1 + ETA) * D1)
            c.path([(x, d), (x, t), (x + w, t), (x + w, d)], color="series2", width=0.9, dash="dashed")
            c.label((x + w, (t + d) / 2), r"(1 + \eta)\,d_1\log q_1", pos="right", color="series2", size="footnotesize")
        c.label((x, d / 2), f"d_{h + 1}", pos="left", size="footnotesize")
        c.label((x + w / 2, 0), rf"\log q_{h + 1}", pos="below", size="footnotesize")
        x += w + 1.6
    c.path([(-0.4, 0), (18.6, 0)], color="ink", width=0.7)
