"""C1, Chapter 12, fig:stf-eigenvalues. The heat equation u_t = u_xx on [0, 1] with u = 0 at both ends, replaced by
the system u' = L u for the values at the N = 20 inner points of a grid with dx = 1/21 (the method of lines). The
eigenvalues of L lie in [-1754, -9.85]. (a) The values h lam_k for h = 1.5e-3 (drawn just above the real axis) and
h = 2e-3 (drawn just below it) against the region of RK4: with the smaller step all of them lie inside, with the
larger the six largest in size lie outside. (b) The largest |u_i| over the inner points when RK4 runs from u_i = 1
to t = 0.1. The program checks the extreme eigenvalue against -4 / dx^2 sin^2(20 pi / 42), the counts of values
outside, and that the run with h = 1.5e-3 ends between 0.4 and 0.55 while the run with h = 2e-3 ends above 10^17."""

import math

import numpy as np

from _c1 import logaxes
from _stf import RK4, draw_boundary, fill_regions, grid, stab
from mhb.figlib import WIDE, figure

N, DX = 20, 1 / 21
L = (np.diag(-2 * np.ones(N)) + np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1)) / DX ** 2
EV = np.linalg.eigvalsh(L)
assert abs(EV.min() + 4 / DX ** 2 * math.sin(20 * math.pi / 42) ** 2) < 1e-9
HS = [1.5e-3, 2e-3]
OUT = [int(np.sum(np.abs(stab(RK4, h * EV)) > 1)) for h in HS]
assert OUT == [0, 6], OUT
RUNS = {}
for h in HS:
    u, pts = np.ones(N), [(0.0, 0.0)]
    for n in range(int(round(0.1 / h))):
        k1 = L @ u
        k2 = L @ (u + h / 2 * k1)
        k3 = L @ (u + h / 2 * k2)
        k4 = L @ (u + h * k3)
        u = u + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        pts.append(((n + 1) * h, math.log10(np.abs(u).max())))
    RUNS[h] = pts
assert 0.4 < 10 ** RUNS[1.5e-3][-1][1] < 0.55 and RUNS[2e-3][-1][1] > 17
XS, YS, Z = grid(-4, 0.5, -3.2, 3.2, 451, 641)
G = np.abs(stab(RK4, Z)) - 1

ALT = ("Two panels. Panel (a) shows the RK4 region, shaded grey, for real parts from -4 to 0.5. Twenty blue dots "
       "just above the real axis run from near 0 to -2.63, all inside the region. Twenty orange dots just below the "
       "axis run from near 0 to -3.51; the six on the far left lie outside the region, past -2.79. Panel (b) plots "
       "the largest value of the solution against t from 0 to 0.1 on a scale of powers of ten. The blue run with "
       "h = 0.0015 stays near 1 and falls to 0.47. The orange run with h = 0.002 climbs like a straight line to "
       "about 10^18.")


@figure("c1-stf-eigenvalues", size=(WIDE, 2.5), panels=2, aspect="auto", alt=ALT)
def plot(a, b):
    n0 = len(a.items)
    a.axes(-4, 0.5, -3.2, 3.2, xlabel="\\operatorname{Re} z", ylabel="\\operatorname{Im} z", xticks=[-4, -3, -2, -1],
           yticks=[-2, -1, 1, 2], grid=True, over=0.2)
    for it in a.items[n0:]:
        if it["kind"] == "label" and it["pos"] in ("below", "below left"):
            it["halo"] = True  # the dots below the real axis run through the tick labels
    fill_regions(a, XS, YS, G, color="muted", k=0.8)
    draw_boundary(a, XS, YS, G, color="ink", width=0.8)
    a.path([(-4, 0), (0.5, 0)], color="ink", width=0.4)
    for i, (h, dy) in enumerate(zip(HS, (0.25, -0.25))):
        for lam in EV:
            a.point((h * lam, dy), r=1.0, color=f"series{i + 1}")
    a.label((-1.7, 0.6), "h = 1.5 \\cdot 10^{-3}", pos="above", size="footnotesize", color="series1", gap=3)
    a.label((-1.7, -0.6), "h = 2 \\cdot 10^{-3}", pos="below", size="footnotesize", color="series2", gap=3)
    a.caption = "$h\\lambda_k$ and the RK4 region"
    logaxes(b, 0, 0.1, -1, 18, xlabel="t", ylabel="\\max_i \\lvert u_i \\rvert", xlog=False, xticks=[0, 0.05, 0.1],
            xticklabels=["0", "0.05", "0.1"], yticks=[0, 6, 12, 18], over=0.005)
    for i, h in enumerate(HS):
        pts = [(t, y) for t, y in RUNS[h] if y >= -1]
        b.polyline(pts, color=f"series{i + 1}", width=1.0)
    b.label((0.07, 0.0), "h = 1.5 \\cdot 10^{-3}", pos="above", size="footnotesize", color="series1", gap=3)
    b.label((0.06, 10.0), "h = 2 \\cdot 10^{-3}", pos="above left", size="footnotesize", color="series2", gap=3)
    b.caption = "RK4 from $u_i = 1$"
