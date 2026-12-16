"""G1, Chapter 5, fig:tcpt-tube. The tube lemma, and an open set with no tube when the factor is not compact.

(a) The slice {0} x Y, with Y = [-1, 1], lies in the open set N = {(x, y) : |x| < w(y)}. The program covers Y by the
open intervals V_i = (m_i - H, m_i + H) and takes U_i = (-u_i, u_i) with u_i below the least value of w on V_i, so that
each box U_i x V_i lies in N; W is the intersection of the U_i, and the tube W x Y lies in N. All of this is checked
on a grid. (b) The open set |x y| < 1 of R x R holds the slice {0} x R. A tube (-e, e) x R is not inside it: the point
(e/2, 4/e) of the tube has x y = 2. The drawn tube has e = 0.5, and the marked point (0.4, 2.6) lies in it and outside the set.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

def w(y):
    return 0.75 + 0.35 * math.sin(2.6 * y + 0.4) + 0.12 * math.cos(5 * y)


YG = np.linspace(-1, 1, 401)
assert min(w(y) for y in YG) > 0.2
H = 0.3
MS = [-1.0, -0.55, -0.1, 0.35, 0.8, 1.0]
assert all(any(abs(y - m) < H for m in MS) for y in YG)
US = [0.92 * min(w(y) for y in YG if abs(y - m) <= H) for m in MS]
WW = min(US)
assert all(WW < w(y) for y in YG)
S = 2.0                                    # the drawn length of the unit in panel (a)
E, Q = 0.5, (0.4, 2.6)
assert abs(Q[0]) < E and abs(Q[0] * Q[1]) >= 1
ALT = ("Two panels. (a) A wavy vertical band N round a vertical segment, the slice; several thin rectangles, the "
       "boxes, cover the slice and stay in the band; a shaded straight vertical strip, the tube, lies in all of them. "
       "(b) The region between the four branches of the hyperbolas x y = 1 and x y = -1, which holds the whole "
       "vertical axis; a dashed vertical strip round the axis leaves the region near the top, at a marked point.")


@figure("g1-tcpt-tube", size=(FULL, 2.4), panels=2, alt=ALT)
def tube(a, b):
    a.view(-3.0, 3.0, -2.9, 2.9)
    right = [(S * w(y), S * y) for y in YG]
    left = [(-S * w(y), S * y) for y in YG[::-1]]
    a.region(right + left, color="series1", k=0.85)
    a.path(right, color="series1", width=0.8, dash="dashed")
    a.path(left, color="series1", width=0.8, dash="dashed")
    a.region([(-S * WW, -S), (S * WW, -S), (S * WW, S), (-S * WW, S)], color="series2", k=0.55)
    for m, u in zip(MS, US):
        y0, y1 = max(m - H, -1.0), min(m + H, 1.0)
        a.polygon([(-S * u, S * y0), (S * u, S * y0), (S * u, S * y1), (-S * u, S * y1)], color="ink", width=0.4)
    a.segment((0, -S), (0, S), color="ink", width=1.5)
    a.label((-2.3, 1.9), "N", pos="center", size="footnotesize", color="series1")
    a.label((0, -S * 1.1), r"W \times Y", pos="below", size="scriptsize", color="series2", gap=2)
    b.view(-3.0, 3.0, -2.9, 2.9)
    xs = np.linspace(0.02, 3.0, 300)
    top = [(-x, min(2.75, 1 / x)) for x in xs[::-1]] + [(x, min(2.75, 1 / x)) for x in xs]
    bot = [(x, -y) for x, y in top[::-1]]
    b.region(top + bot, color="series1", k=0.85)
    b.path([(x, 1 / x) for x in xs if 1 / x <= 2.75], color="series1", width=0.8)
    b.path([(-x, 1 / x) for x in xs if 1 / x <= 2.75], color="series1", width=0.8)
    b.path([(x, -1 / x) for x in xs if 1 / x <= 2.75], color="series1", width=0.8)
    b.path([(-x, -1 / x) for x in xs if 1 / x <= 2.75], color="series1", width=0.8)
    b.segment((-3, 0), (3, 0), color="light", width=0.4)
    b.segment((0, -2.75), (0, 2.75), color="ink", width=1.5)
    b.segment((E, -2.75), (E, 2.75), color="series2", width=0.8, dash="dashed")
    b.segment((-E, -2.75), (-E, 2.75), color="series2", width=0.8, dash="dashed")
    b.point(Q, r=1.8, color="series2")
    b.label((2.0, 1.4), "|xy| < 1", pos="center", size="scriptsize", color="series1")
