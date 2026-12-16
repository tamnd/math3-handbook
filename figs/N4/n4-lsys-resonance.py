"""N4, Chapter 2, fig:lsys-resonance. The resonance curves of y'' + c y' + y = cos(omega t).

The amplitude of the steady state is a(omega) = 1 / sqrt((1 - omega^2)^2 + c^2 omega^2). For c = 0.25, 0.5 and 1 the
program finds the maximum on a fine grid and checks it against omega_r = sqrt(1 - c^2/2) and the height
1 / (c sqrt(1 - c^2/4)): 4.03, 2.07 and 1.15. It marks the peaks with dots.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

CS = (0.25, 0.5, 1.0)
OM = np.linspace(0, 2.5, 2501)


def amp(c, w):
    return 1 / np.sqrt((1 - w * w) ** 2 + (c * w) ** 2)


PEAKS = []
for c in CS:
    a = amp(c, OM)
    k = int(np.argmax(a))
    wr = math.sqrt(1 - c * c / 2)
    h = 1 / (c * math.sqrt(1 - c * c / 4))
    assert abs(OM[k] - wr) < 2e-3 and abs(a[k] - h) < 1e-4
    PEAKS.append((wr, h))
assert [round(h, 2) for _, h in PEAKS] == [4.03, 2.07, 1.15]
assert all(abs(amp(c, 0.0) - 1) < 1e-15 for c in CS)

ALT = ("Three curves of amplitude against the forcing frequency from 0 to 2.5. All start at 1. The curve for c = "
       "0.25 has a tall narrow peak of about 4 just below frequency 1; the curve for c = 0.5 a lower peak of about "
       "2; the curve for c = 1 a low broad hump of about 1.15 near 0.7. Dots mark the peaks. All fall toward 0 for "
       "large frequencies.")
H_IN = 2.4


@figure("n4-lsys-resonance", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def resonance(cv):
    cv.view(-0.15, 2.75, -0.3, 4.6)
    cv.axes(0, 2.5, 0, 4.3, xlabel=r"\omega", ylabel="a", xticks=[0.5, 1, 1.5, 2, 2.5], yticks=[1, 2, 3, 4])
    for c, (wr, h), col in zip(CS, PEAKS, ("series1", "series2", "series3"), strict=True):
        cv.curve([(w, float(amp(c, w))) for w in OM[::5]], color=col, width=1.2)
        cv.point((wr, h), color=col, r=2.0)
        y = 4.0 - 0.45 * CS.index(c)
        cv.segment((1.75, y), (1.95, y), color=col, width=1.2)
        cv.label((1.95, y), f"c = {c:g}", pos="right", color=col)
