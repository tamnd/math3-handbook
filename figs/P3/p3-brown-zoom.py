"""P3, Chapter 13, fig:brown-zoom. A Brownian path zoomed three times.

numpy seed 6. A path on [0, 1] from Lévy's construction at level 18. The panels draw it on windows of width 1, 1/16
and 1/256 around t = 0.4, each at 1024 steps, and the box in each of the first two panels marks the next window. The
program checks that the range of the path over each window, divided by the square root of its width, lies between 0.3
and 5, as Brownian scaling predicts.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(6)


def levy(level):
    m = 2 ** level
    b = np.zeros(m + 1)
    b[m] = rng.standard_normal()
    gap = m
    for n in range(level):
        mids = np.arange(gap // 2, m, gap)
        b[mids] = (b[mids - gap // 2] + b[mids + gap // 2]) / 2 + np.sqrt(2.0 ** -(n + 2)) * rng.standard_normal(
            len(mids))
        gap //= 2
    return b


L = 18
M = 2 ** L
B = levy(L)
WINDOWS = []
for w in (1, 16, 256):
    n = M // w
    lo = 0 if w == 1 else int(round(0.4 * M)) - n // 2
    idx = np.arange(lo, lo + n + 1, n // 1024)
    WINDOWS.append((idx / M, B[idx]))
for t, v in WINDOWS:
    width = t[-1] - t[0]
    assert 0.3 < (v.max() - v.min()) / np.sqrt(width) < 5

ALT = ("Three panels. (a) A rough path on the unit interval with a small box drawn around a piece near t = 0.4. (b) "
       "The piece in the box, enlarged; it is as rough as the whole path and holds a smaller box. (c) The piece in "
       "the smaller box, enlarged again, with the same rough look.")


@figure("p3-brown-zoom", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def zoom(*pans):
    for k, (pan, (t, v)) in enumerate(zip(pans, WINDOWS)):
        lo, hi = float(v.min()), float(v.max())
        pad = 0.08 * (hi - lo)
        pan.axes(float(t[0]), float(t[-1]), lo - pad, hi + pad, xlabel="", ylabel="", xticks=(), yticks=(),
                 origin=(float(t[0]), lo - pad), zero="", over=0)
        pan.curve(list(zip(t, v)), width=0.5)
        if k < 2:
            tn, vn = WINDOWS[k + 1]
            x0, x1, y0, y1 = float(tn[0]), float(tn[-1]), float(vn.min()), float(vn.max())
            pan.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.5, closed=True)
        pan.caption = [r"width $1$", r"width $1/16$", r"width $1/256$"][k]
