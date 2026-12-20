"""C5, Chapter 1, fig:dmx-correlation. The heat map of the sample correlation matrix of the 11 chemical measurements
of the 1599 red wines. A positive entry is a tint of the first series colour and a negative entry a tint of the
second, darker for a larger size; the cells with |r| > 0.5 print their value. The program checks that exactly six
pairs have |r| > 0.5, the largest positive entry 0.672 (fixed acidity and citric acid) and the most negative entry
-0.683 (fixed acidity and pH)."""

import numpy as np

from _dmx import wine
from mhb.figlib import FULL, figure, tint

X, NAMES = wine()
R = np.corrcoef(X, rowvar=False)
P = len(NAMES)
OFF = R - np.eye(P)
BIG = [(j, k) for j in range(P) for k in range(j + 1, P) if abs(R[j, k]) > 0.5]
assert len(BIG) == 6
assert round(OFF.max(), 3) == 0.672 and round(R[0, 2], 3) == 0.672
assert round(R.min(), 3) == -0.683 and round(R[0, 8], 3) == -0.683
LABELS = [n.replace("_", " ") for n in NAMES]

ALT = ("An 11 by 11 grid of coloured cells for the correlations of the wine measurements, with the names on the left "
       "and the numbers 1 to 11 on top. The diagonal is dark blue. Most other cells are pale. The darkest are fixed "
       "acidity with citric acid and with density, 0.67, free with total sulfur dioxide, 0.67, and fixed acidity "
       "with pH, -0.68, in orange.")


@figure("c5-dmx-correlation", size=(FULL, 3.2), aspect="equal", alt=ALT)
def correlation(c):
    for j in range(P):
        c.text((-0.15, -j), f"{j + 1} {LABELS[j]}", pos="left", size="footnotesize")
        c.text((j, 0.75), str(j + 1), size="footnotesize")
        for k in range(P):
            r = R[j, k]
            col = "series1" if r >= 0 else "series2"
            c.path([(k - 0.5, -j - 0.5), (k + 0.5, -j - 0.5), (k + 0.5, -j + 0.5), (k - 0.5, -j + 0.5)],
                   color="white", width=0.4, closed=True, fill=tint(col, 1 - 0.8 * abs(r)), layer=1)
            if j != k and abs(r) > 0.5:
                c.text((k, -j), f"{r:.2f}".replace("-", "$-$"), size="scriptsize", color="white")
    # the scale: tints for r from -1 to 1
    for i, r in enumerate(np.linspace(-1, 1, 9)):
        col = "series1" if r >= 0 else "series2"
        x = P + 0.7
        y = -P + 1 + i * (P - 1) / 8
        c.path([(x, y - 0.55), (x + 0.6, y - 0.55), (x + 0.6, y + 0.55), (x, y + 0.55)], color=None, closed=True,
               fill=tint(col, 1 - 0.8 * abs(r)), layer=1)
        if i % 2 == 0:
            c.text((x + 0.75, y), f"{r:g}".replace("-", "$-$"), pos="right", size="scriptsize")
