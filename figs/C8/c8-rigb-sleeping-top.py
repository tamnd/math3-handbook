"""C8, Chapter 6, fig:rigb-sleeping-top. The effective potential of an upright top with M_z = M_3.

With I1 = m g l = 1 and w = tan^2(theta/2), U_eff = 1 + M3^2 w/2 - 2 w/(1 + w) (eq:rigb-sleeping-potential). The program
asserts that this agrees with eq:rigb-top-energy, that U_eff grows for M3 = 2.5 and M3 = 2, that for M3 = 1.6 it falls
at first and is back at 1 where 1 + w = 4/M3^2 = 1.5625, at theta = 73.7398 degrees with cos(theta) = 0.28.
"""

import math

import numpy as np
from rigbkit import DEG

from mhb.figlib import figure, style


def u_eff(t, m):
    w = math.tan(t / 2) ** 2
    return 1 + m * m * w / 2 - 2 * w / (1 + w)


GRID = np.linspace(0, 100 * DEG, 401)
for m in (2.5, 2.0, 1.6):
    for t in GRID[1:]:
        direct = (m - m * math.cos(t)) ** 2 / (2 * math.sin(t) ** 2) + math.cos(t)
        assert abs(direct - u_eff(t, m)) < 1e-9
assert np.all(np.diff([u_eff(t, 2.5) for t in GRID]) > 0) and np.all(np.diff([u_eff(t, 2.0) for t in GRID]) > 0)
BACK = math.acos(0.28)
assert abs(u_eff(BACK, 1.6) - 1) < 1e-12 and abs(BACK / DEG - 73.7398) < 1e-4
assert all(u_eff(t, 1.6) < 1 for t in np.linspace(1e-3, BACK - 1e-3, 500))

ALT = ("Three graphs over the angle from 0 to 100 degrees, all starting at the height 1. The one for M_3 = 2.5 rises at "
       "once. The one for M_3 = 2 is flat at first and then rises. The one for M_3 = 1.6 falls to a minimum near 53 "
       "degrees and comes back to the height 1 at a dot at 73.74 degrees.")


@figure("c8-rigb-sleeping-top", size=(4.5, 2.6), aspect="auto", alt=ALT)
def sleeping(c):
    top = 1.42
    c.axes(0, 100, 0.86, top, xlabel=r"\theta", ylabel=r"U_{\mathrm{eff}}", xticks=(30, 60, 90),
           xticklabels=("30°", "60°", "90°"), yticks=(1,), origin=(0, 0.86), zero="", over=0.03)
    c.segment((0, 1), (100, 1), color="muted", width=style.CTRL, dash="dashed")
    for m, col, name in ((2.5, "series1", "M_3 = 2.5"), (2.0, "series3", "M_3 = 2"), (1.6, "series2", "M_3 = 1.6")):
        pts = [(t / DEG, u_eff(t, m)) for t in GRID if u_eff(t, m) <= top]
        c.curve(pts, color=col)
        c.label(pts[-1], name, pos="above" if m > 1.7 else "above", size="footnotesize", gap=3, color=col)
    c.point((BACK / DEG, 1), color="ink", r=2.2)
    c.label((BACK / DEG, 1), "73.74°", pos="below right", size="footnotesize", gap=4)
