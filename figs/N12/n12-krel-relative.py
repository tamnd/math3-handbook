"""N12, Chapter 7, fig:krel-relative. The potential -1/|x| on Gaussians of shrinking width.

(a) The Gaussians u = exp(-r^2 / 2 s^2) normalized in L^2(R^3), that is pi^(-3/4) s^(-3/2) exp(-r^2 / 2 s^2), for
s = 1, 1/2, 1/4 against r. (b) The ratios ||V u|| / ||u|| = sqrt(2) / s and ||V u|| / ||Delta u|| = sqrt(8/15) s of
eq:krel-gaussian-ratios against s, on logarithmic scales (log10 of both). The program checks the three norms of
the text by radial quadrature.
"""

import numpy as np

from mhb.figlib import FULL, figure

R = np.linspace(0, 40, 400001)


def norms(s):
    u = np.exp(-R ** 2 / (2 * s ** 2))
    lap = (R ** 2 / s ** 4 - 3 / s ** 2) * u
    w = 4 * np.pi * R ** 2
    return (np.trapezoid(u ** 2 * w, R), np.trapezoid(u ** 2 * 4 * np.pi, R), np.trapezoid(lap ** 2 * w, R))


for s in (0.5, 1.0, 2.0):
    nu, nv, nd = norms(s)
    assert abs(nu - np.pi ** 1.5 * s ** 3) < 1e-6 * nu
    assert abs(nv - 2 * np.pi ** 1.5 * s) < 1e-6 * nv
    assert abs(nd - 3.75 * np.pi ** 1.5 / s) < 1e-6 * nd

ALT = ("Two panels. Left: three bell-shaped radial profiles against r, for s = 1, 1/2 and 1/4; the narrower ones "
       "are taller, the narrowest reaching 3.4 at r = 0. Right: on logarithmic axes with s from 0.01 to 10, a line "
       "of slope -1 for ||Vu||/||u|| and a line of slope 1 for ||Vu||/||Delta u||.")


def gauss(s):
    return lambda r: np.pi ** -0.75 * s ** -1.5 * np.exp(-r * r / (2 * s * s))


@figure("n12-krel-relative", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def relative(a, b):
    a.axes(0, 3, 0, 3.6, xlabel="r", ylabel="", xticks=[1, 2, 3], yticks=[1, 2, 3])
    for s, col in ((1.0, "series1"), (0.5, "series2"), (0.25, "series3")):
        a.function(gauss(s), 0, 3, n=300, color=col)
    a.label((0.25, gauss(0.25)(0.25)), "s = \\tfrac14", pos="right", size="scriptsize", color="series3")
    a.label((0.6, gauss(0.5)(0.6)), "s = \\tfrac12", pos="right", size="scriptsize", color="series2")
    a.label((1.3, gauss(1.0)(1.3)), "s = 1", pos="above right", size="scriptsize", color="series1")
    b.axes(-2, 1, -2.5, 2.5, xlabel="s", ylabel="", xticks=[-2, -1, 0, 1], yticks=[-2, -1, 0, 1, 2],
           xticklabels=["10^{-2}", "10^{-1}", "1", "10"], yticklabels=["10^{-2}", "10^{-1}", "1", "10", "10^{2}"],
           origin=(-2, -2.5), zero="")
    b.function(lambda t: np.log10(np.sqrt(2)) - t, -2, 1, n=50, ymax=2.5, color="series1")
    b.function(lambda t: np.log10(np.sqrt(8 / 15)) + t, -2, 1, n=50, color="series2")
    b.label((-1.6, np.log10(np.sqrt(2)) + 1.6), "\\lVert V u \\rVert / \\lVert u \\rVert", pos="above right",
            size="scriptsize", color="series1")
    b.label((0.5, np.log10(np.sqrt(8 / 15)) + 0.5), "\\lVert V u \\rVert / \\lVert \\Delta u \\rVert",
            pos="below right", size="scriptsize", color="series2")
    a.caption = r"normalized Gaussians"
    b.caption = r"the two ratios, on log scales"
