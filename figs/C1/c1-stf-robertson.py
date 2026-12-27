"""C1, Chapter 12, fig:stf-robertson. Robertson's problem, y1' = -0.04 y1 + 10^4 y2 y3, y2' = 0.04 y1 - 10^4 y2 y3
- 3 10^7 y2^2, y3' = 3 10^7 y2^2, from y = (1, 0, 0). (a) The three concentrations for 10^-5 <= t <= 10^5, with y2
drawn 10^4 times larger, from the Radau IIA method of order 5 run between 241 times spaced evenly in log t. (b) The
accepted step sizes on [0, 40] at rtol = 10^-6: the 23 steps of Radau IIA and those of the Dormand-Prince pair. The
program checks that y1 + y2 + y3 stays 1, that the Radau value at t = 40 agrees with the reference to 10^-7, that
Radau takes at most 30 steps, that Dormand-Prince takes between 35000 and 37000 (the alt says about 36000: the
exact count moves with the numpy of the computer, 36134 or 36141 against the 36140 of the text), and that its
last 1000 steps average between 5 10^-4 and 2 10^-3 (the stability limit of about 3.3 / 3500 is near 10^-3)."""

import math

import numpy as np

from _c1 import logaxes
from _osm import dopri
from _stf import ROBERTSON_40, radau, robertson, robertson_jac
from mhb.figlib import WIDE, figure

# (a) A dense run: Radau between times 10^(-6 + k / 24).
TT = [0.0] + [10 ** (-6 + k / 24) for k in range(0, 265)]
Y = [np.array([1.0, 0.0, 0.0])]
for a, b in zip(TT, TT[1:]):
    _, ys, _, _, _ = radau(robertson, robertson_jac, a, b, Y[-1], 1e-8, 1e-12, min(1e-6, b - a))
    Y.append(ys[-1])
Y = np.array(Y)
assert np.abs(Y.sum(axis=1) - 1).max() < 1e-9
PEAK = Y[:, 1].max()
assert 3.6e-5 < PEAK < 3.7e-5, PEAK

# (b) Step sizes on [0, 40].
TR, YR, HR, _, _ = radau(robertson, robertson_jac, 0, 40, [1.0, 0.0, 0.0], 1e-6, 1e-10, 1e-6)
assert np.abs(YR[-1] - ROBERTSON_40).max() < 1e-7 and len(HR) <= 30, len(HR)
TD, YD, EVD, REJD = dopri(robertson, 0, 40, [1.0, 0.0, 0.0], 1e-6, 1e-6)
HD = np.diff(TD)
assert 35000 < len(HD) < 37000 and 5e-4 < HD[-1000:].mean() < 2e-3, (len(HD), HD[-1000:].mean())
IDX = np.unique(np.geomspace(1, len(HD) - 1, 500).astype(int))
NR = len(HR)

ALT = ("Two panels. Panel (a) shows the three concentrations against t from 10^-5 to 10^5 on a scale of powers of "
       "ten. y1 starts at 1, stays near 1 until t = 1 and falls to 0.02 at t = 10^5. y3 does the opposite and "
       "rises to 0.98. y2, drawn 10^4 times larger, rises to 0.36 by t = 10^-2, stays there "
       "until t = 0.1 and then falls slowly. "
       f"Panel (b) shows the step size against t on [10^-6, 40], both on powers of ten. The {NR} Radau dots climb "
       "from 10^-6 to about 15. The Dormand-Prince line, about 36000 steps, climbs with them to about 10^-3 near "
       "t = 10^-2 and then stays between 10^-3 and 2 x 10^-3 to the end, with small jags.")


@figure("c1-stf-robertson", size=(WIDE, 2.4), panels=2, aspect="auto", alt=ALT)
def plot(a, b):
    logaxes(a, -5, 5, 0, 1, xlabel="t", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0, 0.5, 1], ylog=False,
            yticklabels=["0", "0.5", "1"], over=0.05)
    for j, (name, sc, col) in enumerate((("y_1", 1, "series1"), ("10^4 y_2", 1e4, "series2"),
                                         ("y_3", 1, "series3"))):
        pts = [(math.log10(t), sc * y[j]) for t, y in zip(TT, Y) if t >= 1e-5]
        a.polyline(pts, color=col, width=1.0)
    a.label((-4.5, 0.93), "y_1", pos="below", size="footnotesize", color="series1")
    a.label((-1.5, 0.36), "10^4 y_2", pos="above", size="footnotesize", color="series2", gap=3)
    a.label((-4.5, 0.02), "y_3", pos="above", size="footnotesize", color="series3", gap=3)
    a.caption = "concentrations"
    logaxes(b, -6, 2, -6, 2, xlabel="t", ylabel="h", xticks=[-6, -4, -2, 0, 2], yticks=[-6, -4, -2, 0, 2],
            over=0.05)
    pts = [(math.log10(TD[i + 1]), math.log10(HD[i])) for i in IDX]
    b.polyline(pts, color="series1", width=0.8)
    for t, h in zip(TR[1:], HR):
        b.point((math.log10(t), math.log10(h)), r=1.3, color="series2")
    b.label((0.0, -3.0), "\\text{Dormand-Prince}", pos="below", size="footnotesize", color="series1", gap=3)
    b.label((-1.0, 0.5), "\\text{Radau IIA}", pos="above left", size="footnotesize", color="series2", gap=3)
    b.caption = "step sizes"
