"""C6, Chapter 3, fig:fftp-overlap. Three blocks of 20 samples, filtered one by one with 9 equal taps, and the sum.

The program checks that the sum of the three outputs is the convolution of the whole signal."""

import numpy as np

from _fftp import noise
from mhb.figlib import FULL, figure

TAPS, B, K = 9, 20, 3
LOW = -5.7
h = np.full(TAPS, 1 / TAPS)
n = np.arange(B * K)
x = 0.7 + 0.45 * np.sin(2 * np.pi * n / 37) + 0.22 * noise(3, B * K)
total = np.zeros(B * K + TAPS - 1)
outs = []
for j in range(K):
    y = np.convolve(h, x[j * B:(j + 1) * B])
    assert len(y) == 28
    outs.append(y)
    total[j * B:j * B + len(y)] += y
assert np.allclose(total, np.convolve(h, x))
ALT = ("Five rows over the same axis from 0 to 68. First row: 60 samples as stems, with dashed vertical cuts at 20 and 40. "
       "Next three rows: the filtered blocks, each 28 long, which start at 0, 20 and 40. Each rises at its start and falls "
       "at its end. Last row: their sum, a smooth curve. The places 20 to 27, 40 to 47 are shaded.")


@figure("c6-fftp-overlap", size=(FULL, 3.4), aspect="auto", alt=ALT)
def overlap(c):
    end = B * K + TAPS - 1
    for a in (B, 2 * B):
        c.region([(a - 0.5, LOW), (a + TAPS - 1.5, LOW), (a + TAPS - 1.5, -0.35), (a - 0.5, -0.35)], color="muted", k=0.8)
        c.segment((a - 0.5, -0.1), (a - 0.5, 1.45), color="ink", width=0.6, dash="dashed")
    rows = [("x", 0.0), ("h * x_0", -1.6), ("h * x_1", -2.9), ("h * x_2", -4.2), ("h * x", LOW)]
    for name, y in rows:
        c.construction((-0.5, y), (end, y))
        c.label((-1, y + 0.4), name, pos="left", size="footnotesize")
    for i, v in enumerate(x):
        c.segment((i, 0), (i, float(v)), color="ink", width=0.7)
        c.point((i, float(v)), color="ink", r=1.0)
    for j, dash in enumerate(("solid", "dashed", "dotted")):
        y = rows[j + 1][1]
        pts = [(j * B + i, y + float(v)) for i, v in enumerate(outs[j])]
        c.polyline(pts, color="accent", width=1.0, dash=dash)
    c.polyline([(i, rows[4][1] + float(v)) for i, v in enumerate(total)], color="accent", width=1.0)
    for t in range(0, 61, 20):
        c.tick((t, LOW), (0, 1))
        c.label((t, LOW), str(t), pos="below", size="footnotesize", gap=2.6)
    c.label((end, LOW), "n", pos="below", size="footnotesize")
