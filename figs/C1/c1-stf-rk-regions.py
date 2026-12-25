"""C1, Chapter 12, fig:stf-rk-regions. The regions of absolute stability |R(z)| <= 1 of five explicit Runge-Kutta
methods: Euler (order 1), Heun (2), Kutta's third order method (3), the classical RK4 (4) and the fifth order
Dormand-Prince method (the shaded region). The program draws the curves |R(z)| = 1 from a grid by marching squares and
checks the points where the regions meet the negative real axis: -2, -2, -2.51, -2.79 and -3.31. It also checks that
each region lies inside the window (|R| > 1 on its edge), and that the Dormand-Prince region has two small islands in
the right half plane near 0.95 +- 3.6i, where |R| falls to 0.02."""

import numpy as np

from _stf import EULER, HEUN, RK3, RK4, contours, dopri_tableau, draw_boundary, fill_regions, grid, stab
from mhb.figlib import WIDE, figure
from mhb.figlib.style import SERIES_DASH

METHODS = [("\\text{Euler}", EULER), ("\\text{Heun}", HEUN), ("\\text{RK3}", RK3), ("\\text{RK4}", RK4),
           ("\\text{DoPri}", dopri_tableau())]
X0, X1, Y0, Y1 = -4.0, 1.5, -4.0, 4.0
XS, YS, Z = grid(X0, X1, Y0, Y1, 551, 801)
G = [np.abs(stab(t, Z)) - 1 for _, t in METHODS]
CUT = []
x = np.linspace(-4, 0, 400001)
for _, t in METHODS:
    CUT.append(x[np.abs(stab(t, x)) <= 1].min())
for got, want in zip(CUT, [-2, -2, -2.5127, -2.7853, -3.3066]):
    assert abs(got - want) < 2e-3, (got, want)
for g in G:
    assert min(g[0].min(), g[-1].min(), g[:, 0].min(), g[:, -1].min()) > 0
ISL = np.abs(stab(METHODS[-1][1], Z[(YS > 3.3) & (YS < 3.9)][:, (XS > 0.6) & (XS < 1.3)]))
assert ISL.min() < 0.03, ISL.min()
TOPS = []
for g in G:
    pts = [p for ln in contours(XS, YS, g) for p in ln]
    TOPS.append(max(pts, key=lambda p: p[1]))

ALT = ("The complex plane from -4 to 1.5 across and -4 to 4 up, with five closed curves around the left half. Each "
       "of the first three lies inside the next. The Euler curve is the circle of radius 1 about -1. The Heun curve "
       "is an oval through -2 that reaches 1.75 up. The RK3 curve reaches -2.51 on the real axis and crosses the "
       "imaginary axis at 1.73. The RK4 curve reaches -2.79 and crosses the imaginary axis at 2.83. The shaded "
       "Dormand-Prince region contains the first three but not all of the RK4 region; it reaches -3.31 and 3.09 up, "
       "and it has two small shaded islands in the right half plane near 0.95 plus or minus 3.6i.")


@figure("c1-stf-rk-regions", size=(WIDE, 3.0), aspect="equal", alt=ALT)
def plot(c):
    c.axes(X0, X1, Y0, Y1, xlabel="\\operatorname{Re} z", ylabel="\\operatorname{Im} z", xticks=[-4, -3, -2, -1],
           yticks=[-3, -2, -1, 1, 2, 3], grid=True, over=0.2)
    # The circle of Euler and the curve of RK4 run through these tick labels.
    for it in c.items:
        if it["kind"] == "label" and (it["text"], it["pos"]) in (("$-2$", "below"), ("$-3$", "below"), ("$3$", "left"), ("$-3$", "left")):
            it["halo"] = True
    fill_regions(c, XS, YS, G[-1], color="series5", k=0.85)
    for i, (name, _) in enumerate(METHODS):
        draw_boundary(c, XS, YS, G[i], color=f"series{i + 1}", width=1.0, dash=SERIES_DASH[i])
        c.label(TOPS[i], name, pos="above left" if i == 3 else "above", size="footnotesize",
                color=f"series{i + 1}", gap=1.5, halo=i in (1, 2, 3))  # Heun, RK3 and RK4 sit on the next curve out
