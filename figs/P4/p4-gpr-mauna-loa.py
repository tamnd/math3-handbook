"""P4, Chapter 9, fig:gpr-mauna-loa. The prediction of the CO2 record for 2016 to 2025 from the months to 2015.

The parameters are those of the two highest maxima of the likelihood, from examples/P4/gaussproc/maunaloa.go. The
band is 1.96 standard deviations of a noisy value. The program computes the predictions again and checks the numbers
of the table in the text: the mean errors, the months inside the band, and December 2025.
"""

import numpy as np

from _gpr import band, mauna_loa, pts, record
from mhb.figlib import FULL, figure

LONG = [195.2, 127.4, 2.816, 145.8, 1.506, 0.6870, 1.213, 1, 0.1990, 0.1293, 0.1975]
SHORT = [60.29, 35.65, 2.804, 143.8, 1.504, 0.5869, 1.057, 1, 0.1956, 0.1267, 0.1971]
YEAR, T, V = record()
OLD, NEW = YEAR <= 2015, YEAR > 2015
MEAN = V[OLD].mean()
assert f"{MEAN:.2f}" == "351.23" and NEW.sum() == 120
FITS = []
for p, want in ((LONG, ["2.30", "50", "3.98", "3.01"]), (SHORT, ["0.98", "117", "1.86", "5.72"])):
    t, s = T[OLD], T[NEW]
    A = mauna_loa(p, t[:, None] - t[None, :]) + p[10] ** 2 * np.eye(len(t))
    k = mauna_loa(p, s[:, None] - t[None, :])
    m = MEAN + k @ np.linalg.solve(A, V[OLD] - MEAN)
    half = 1.96 * np.sqrt(mauna_loa(p, 0) + p[10] ** 2 - np.sum(k.T * np.linalg.solve(A, k.T), axis=0))
    e = V[NEW] - m
    assert [f"{e.mean():.2f}", str((np.abs(e) <= half).sum()), f"{e[-1]:.2f}", f"{half[-1]:.2f}"] == want
    FITS.append((m, half))

ALT = ("Two panels from 2016 to 2025, each with a wavy shaded band around a wavy curve that rises, and with dots for "
       "the measured months. (a) The band is narrow, and in the later years most dots lie above it. (b) The band gets "
       "wide with the years. Most dots lie in its upper half and nearly all are inside.")


@figure("p4-gpr-mauna-loa", size=(FULL, 2.5), panels=2, aspect="auto", alt=ALT)
def mauna(a, b):
    for p, (m, half), name in zip((a, b), FITS, ("best maximum", "second maximum")):
        p.axes(2015.6, 2026.4, 396, 434, xlabel="", ylabel=r"\text{ppm}", xticks=[2016, 2019, 2022, 2025],
               yticks=[400, 410, 420, 430], over=0.4, origin=(2015.6, 396), zero="")
        p.region(band(T[NEW], m - half, m + half), color="accent", k=0.8)
        p.curve(pts(T[NEW], m), color="accent", width=0.7)
        for q in pts(T[NEW], V[NEW]):
            p.point(q, color="ink", r=0.6)
        p.caption = name
