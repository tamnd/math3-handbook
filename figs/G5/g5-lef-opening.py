"""G5, Chapter 12, fig:lef-opening. The map z -> z^3 of the circle, drawn on angles.

The point e^(2 pi i t) goes to e^(2 pi i 3t), so on the square [0, 1]^2 of angles the graph is 3t modulo 1, three
segments of slope 3. The diagonal is dashed. The graph meets the diagonal where 2t is an integer, at t = 0 and
t = 1/2; the corner (1, 1) is the same point of the torus as (0, 0) and is drawn hollow. The program checks the two
crossings exactly with fractions, then finds the grid points t = k/3600 where 3t modulo 1 equals t to within
1e-12, and checks that there are two, as |1 - 3| = 2.
"""

from fractions import Fraction

import numpy as np

from mhb.figlib import FULL, figure

PIECES = [((Fraction(k, 3), Fraction(0)), (Fraction(k + 1, 3), Fraction(1))) for k in range(3)]
for (t0, y0), (t1, y1) in PIECES:
    assert y0 == 3 * t0 - int(3 * t0) and (y1 - y0) / (t1 - t0) == 3

FIXED = [Fraction(m, 2) for m in range(2)]
for t in FIXED:
    assert (3 * t - t).denominator == 1
T = np.arange(0, 1, 1 / 3600)
fixed_grid = [t for t in T if abs(((3 * t) % 1) - t) < 1e-12]
assert len(fixed_grid) == 2 == abs(1 - 3)

ALT = ("A unit square with a dashed diagonal and three parallel segments of slope three, the graph of three t "
       "modulo one. The graph meets the diagonal at the corner zero and at the centre one half; the opposite "
       "corner is drawn hollow, since it is the same point as zero.")


@figure("g5-lef-opening", size=(FULL * 0.55, 2.55), alt=ALT)
def plot(ax):
    sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
    ax.polygon(sq, color="muted", width=0.6)
    ax.segment((0, 0), (1, 1), color="muted", width=0.6, dash="dashed")
    for (t0, y0), (t1, y1) in PIECES:
        ax.curve([(float(t0), float(y0)), (float(t1), float(y1))], width=1.2)
    for t in FIXED:
        ax.point((float(t), float(t)), r=2.1)
    ax.point((1, 1), r=2.1, hollow=True)
    for x, lab in ((0, "0"), (1 / 3, r"\frac{1}{3}"), (0.5, r"\frac{1}{2}"), (2 / 3, r"\frac{2}{3}"), (1, "1")):
        ax.tick((x, 0), (0, 1))
        ax.label((x, 0), lab, pos="below", size="footnotesize", gap=2.6)
    ax.label((0.5, -0.17), "t", pos="below", size="footnotesize")
    ax.label((-0.03, 0.5), r"3t \bmod 1", pos="left", size="footnotesize")
    ax.view(-0.42, 1.08, -0.3, 1.08)
