"""C6, Chapter 3, fig:fftp-windows. Four windows of length 64 and their transforms in decibels relative to the peak.

The program finds the highest side lobe of each window on a fine grid and checks the levels of the text."""

import numpy as np

from _fftp import at, cosine, db, kaiser
from mhb.figlib import FULL, figure

N = 64
GRID = np.linspace(0, N / 2, 32001)


def lobe(w):
    """The level of the highest side lobe: the largest value after the first minimum."""
    g = np.abs(at(w, GRID)) / np.sum(w)
    first = next(i for i in range(1, len(g) - 1) if g[i] < g[i - 1] and g[i] <= g[i + 1])
    i = first + int(np.argmax(g[first:]))
    return float(db(g[i])), float(GRID[i])


WINDOWS = [("rectangular", cosine(N, 1), -13.25), ("Hann", cosine(N, 0.5, 0.5), -31.47),
           ("Blackman", cosine(N, 0.42, 0.5, 0.08), -58.11), (r"Kaiser, $\beta = 8.6$", kaiser(N, 8.6), -63.37)]
for name, w, level in WINDOWS:
    assert abs(lobe(w)[0] - level) < 0.005, (name, lobe(w))
assert abs(lobe(cosine(N, 0.54, 0.46))[0] + 42.45) < 0.005
LOW, X = -100, 12
ALT = ("Four panels, one for each window: rectangular, Hann, Blackman and Kaiser. Each has a small picture of the "
       "window and a curve of its transform in decibels against the distance from the peak, 0 to 12 bins. The main "
       "lobe gets wider from the first panel to the third and is nearly as wide in the fourth, and the side lobes "
       "get lower from panel to panel. Dashed lines are at minus 13, minus 31, minus 58 and minus 63 decibels.")


@figure("c6-fftp-windows", size=(FULL, 3.6), panels=4, cols=2, share=False, aspect="auto", alt=ALT)
def windows(*cs):
    s = np.linspace(0, X, 1201)
    for c, (name, w, _) in zip(cs, WINDOWS):
        c.axes(0, X + 0.5, LOW, 6, xlabel="", ylabel="", origin=(0, LOW), xticks=range(0, X + 1, 2), zero="",
               yticks=range(LOW, 1, 20), over=0.0)
        level, _ = lobe(w)
        c.segment((0, level), (X, level), color="ink", width=0.6, dash="dashed")
        g = np.maximum(db(at(w, s) / np.sum(w)), LOW)
        c.polyline(list(zip(s.tolist(), g.tolist())), color="accent", width=0.9)
        x0, x1, y0, y1 = 8.4, 11.8, *((-10.5, -1) if name == "rectangular" else (-27, 0))
        c.segment((x0, y0), (x1, y0), color="muted", width=0.4)
        for n in range(0, N, 2):
            p = x0 + (x1 - x0) * n / (N - 2)
            c.segment((p, y0), (p, y0 + (y1 - y0) * float(w[n])), color="muted", width=0.6)
        c.caption = name
