"""C3, Chapter 5, fig:svdc-tls. A line through the origin fitted to 12 centred points with errors in both
coordinates: least squares measures the vertical distances, total least squares the perpendicular ones.

The points are (t_i, y_i) with t_i = -2.75 + 0.5 i + 2 u_i and y_i = 0.8 (-2.75 + 0.5 i) + 2 w_i, i = 0..11,
where u and w are lcg(12, 31) and lcg(12, 4321), and then both coordinates are centred. The program checks the
numbers in the text: the least squares slope is 0.67 and the total least squares slope 0.82; the TLS slope is
-v_12 / v_22 of the last right singular vector of [t, y], it equals (t^T t - sigma_2^2)^-1 t^T y, it is larger than
the LS slope, and the sum of the squared perpendicular distances is sigma_2^2 = 5.42, below the 5.81 of the LS
line."""

import math

import numpy as np

from _svdc import lcg
from mhb.figlib import WIDE, figure

S0 = -2.75 + 0.5 * np.arange(12)
T = S0 + 2 * lcg(12, 31)
Y = 0.8 * S0 + 2 * lcg(12, 4321)
T, Y = T - T.mean(), Y - Y.mean()
LS = (T @ Y) / (T @ T)
_, SIG, VT = np.linalg.svd(np.column_stack([T, Y]))
TLS = -VT[1, 0] / VT[1, 1]
assert abs(TLS - (T @ Y) / (T @ T - SIG[1] ** 2)) < 1e-12 and SIG[0] > SIG[1]
assert abs(TLS) > abs(LS)
PERP_TLS = np.sum((Y - TLS * T) ** 2) / (1 + TLS ** 2)
PERP_LS = np.sum((Y - LS * T) ** 2) / (1 + LS ** 2)
assert abs(PERP_TLS - SIG[1] ** 2) < 1e-12 and PERP_TLS < PERP_LS
assert abs(LS - 0.665) < 1e-3 and abs(TLS - 0.818) < 1e-3
assert abs(SIG[1] ** 2 - 5.42) < 5e-3 and abs(PERP_LS - 5.81) < 5e-3

ALT = ("Two panels with the same 12 points scattered along a rising line through the origin. On the left the "
       "least squares line has slope 0.67 and each point is joined to it by a vertical segment. On the right the "
       "total least squares line has slope 0.82 and each point is joined to it by a segment perpendicular to "
       "the line.")


def panel(c, slope, perp):
    c.axes(-3.4, 3.4, -2.6, 2.6, xlabel="t", ylabel="y", xticks=[-2, 2], yticks=[-2, 2], zero="", over=0.2)
    c.polyline([(-3.2, -3.2 * slope), (3.2, 3.2 * slope)], color="accent", width=1.1)
    for t, y in zip(T, Y):
        if perp:
            s = (t + slope * y) / (1 + slope ** 2)
            foot = (s, slope * s)
        else:
            foot = (t, slope * t)
        c.segment((t, y), foot, color="muted", width=0.7)
        c.point((t, y), r=1.6, color="ink")


@figure("c3-svdc-tls", size=(WIDE, 2.2), panels=2, alt=ALT)
def tls(a, b):
    panel(a, LS, False)
    a.caption = "least squares"
    panel(b, TLS, True)
    b.caption = "total least squares"
