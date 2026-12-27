"""N15, Chapter 3, fig:dhol-gap. A series that stops at every point of the unit circle.

The program sums the first 13 terms of the series of z^(2^k) and checks the peaks near pi/2, pi and 3 pi/2, and the
step of about 1 on three radii.
"""

import numpy as np

from mhb.figlib import WIDE, figure

K = 13


def size(r, t):
    """The modulus of the sum of the first 13 terms at the points r exp(i t)."""
    k = 2 ** np.arange(K)
    return np.abs(np.sum(np.power.outer(r, k) * np.exp(1j * np.multiply.outer(t, k)), axis=-1))


T = np.linspace(0, 2 * np.pi, 641)
OUTER, INNER = size(np.full_like(T, 0.99), T), size(np.full_like(T, 0.9), T)
assert np.argmax(OUTER) in (0, 640) and 6.2 < OUTER.max() < 6.4 and 3.0 < INNER.max() < 3.1
for q in (np.pi / 2, np.pi, 3 * np.pi / 2):
    near = np.abs(T - q) < 0.1
    assert np.abs(T[near][np.argmax(OUTER[near])] - q) < 0.03
S = 9.6 / (2 * np.pi)
M = np.arange(1, 11)
ANGLES = (0, np.pi / 2, 3 * np.pi / 4)
ROWS = [size(1 - 0.5 ** M, np.full(10, q)) for q in ANGLES]
for row in ROWS:
    assert np.all(np.abs(np.diff(row)[5:] - 1) < 0.15)

ALT = ("Two charts. Left: the modulus over the angle from 0 to 2 pi. The curve for the radius 0.99 has many narrow "
       "peaks. The highest is about 6.3 at 0 and 2 pi, and there is a peak of about 4.3 at pi. The curve for the "
       "radius 0.9 is smoother and mostly lower and has the height 3 at 0. Right: three rows of dots against m from "
       "1 to 10. From m = 6 on each row rises by about 1 in each step. The row for the angle 0 is the highest.")


@figure("n15-dhol-gap", size=(WIDE, 2.2), panels=2, alt=ALT)
def gap(a, b):
    a.axes(0, 10.6, 0, 11, xlabel=r"\theta", ylabel="", xticks=(), yticks=(), zero="", over=0.08)
    a.path(np.column_stack([S * T, 1.6 * INNER]), color="muted", width=1.0)
    a.path(np.column_stack([S * T, 1.6 * OUTER]), color="accent", width=0.8)
    for x, s in ((0, "0"), (np.pi, r"\pi"), (2 * np.pi, r"2\pi")):
        a.tick((S * x, 0), (0, 1))
        a.label((S * x, 0), s, pos="below", size="footnotesize")
    for y in (2, 4, 6):
        a.tick((0, 1.6 * y), (1, 0))
        a.label((0, 1.6 * y), str(y), pos="left", size="footnotesize")
    b.axes(0, 10.6, 0, 11, xlabel="m", ylabel="", xticks=(5, 10), yticks=(5, 10), zero="", over=0.08)
    for row, c, s in zip(ROWS, ("accent", "ink", "muted"), ("0", r"\pi/2", r"3\pi/4")):
        b.path(np.column_stack([M, row]), color=c, width=0.7)
        for x, y in zip(M, row):
            b.point((x, y), color=c, r=1.5)
        b.label((M[-1], row[-1]), s, pos="right", color=c, size="footnotesize")
    a.caption, b.caption = "two circles", "three radii"
