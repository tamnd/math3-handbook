"""N16, Chapter 7, fig:kpm-cyclic. The map W for the function f = 1_[1] - 1/6 on a Markov shift.

Left: a path x and the values of f, Uf and U^2 f along its orbit; each row is the row above, shifted by one place to
the left. Right: the images 1, e_1 and e_2 (real parts) and the density of the spectral measure. The program asserts
the shift, and that the inner products of e_j and e_k for the density are the correlations (5/36) 0.4^|j - k|.
"""

import cmath
import math

from mhb.figlib import FULL, figure, tint

X = [int(c) for c in "0001100000010001110000000"]
L = 21


def value(i):
    """U^i f at the points T^k x, for 0 <= k < L."""
    return [X[k + i] - 1 / 6 for k in range(L)]


ROWS = [value(0), value(1), value(2)]
for r, s in zip(ROWS, ROWS[1:]):
    assert s[:-1] == r[1:]


def density(x):
    return 5 / 36 * 0.84 / (1.16 - 0.8 * math.cos(2 * math.pi * x))


for j in range(3):
    for k in range(3):
        s = sum(density(i / 512) * cmath.exp(2j * math.pi * (j - k) * i / 512) for i in range(512)) / 512
        assert abs(s - 5 / 36 * 0.4 ** abs(j - k)) < 1e-12

ALT = ("Left, a row of zeros and ones and under it three rows of steps. Each row of steps is the row above it, moved one "
       "place to the left. Right, over the interval from 0 to 1 a horizontal line at height 1, a cosine with one "
       "period, a cosine with two periods, and a low grey region that is highest at both ends.")


@figure("n16-kpm-cyclic", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", ratios=(1.35, 1.0), alt=ALT)
def cyclic(left, right):
    for k in range(L):
        left.label((k + 0.5, 4.4), str(X[k]), pos="center", size="footnotesize",
                   color="accent" if X[k] else "ink")
    left.label((-0.2, 4.4), "x", pos="left", size="footnotesize")
    for r, (row, name) in enumerate(zip(ROWS, ("f", "Uf", "U^2f"))):
        y = 2.9 - 1.45 * r
        run = []
        for k, v in enumerate(row):
            run += [(k, y + v), (k + 1, y + v)]
        left.segment((0, y), (L, y), color="muted", width=0.4)
        left.polyline(run, color="accent", width=1.0)
        left.label((-0.2, y + 0.1), name, pos="left", size="footnotesize")
    right.axes(0, 1.03, -1.1, 1.2, xlabel="x", ylabel="", xticks=[0.5, 1], xticklabels=[r"\tfrac12", "1"],
               yticks=[-1, 0, 1], yticklabels=["-1", "0", "1"], origin=(0, -1.1), zero="", over=0.0)
    xs = [j / 120 for j in range(121)]
    right.polygon([(0, 0)] + [(x, density(x)) for x in xs] + [(1, 0)], fill=tint("ink", 0.8), color=None)
    right.segment((0, 0), (1, 0), color="muted", width=0.4)
    right.segment((0, 1), (1, 1), color="ink", width=0.9)
    right.polyline([(x, math.cos(2 * math.pi * x)) for x in xs], color="accent", width=1.1)
    right.polyline([(x, math.cos(4 * math.pi * x)) for x in xs], color="accent", width=0.9, dash="dashed")
    right.label((0.3, 1), "1", pos="above", size="footnotesize")
    right.label((0.5, -0.97), "e_1", pos="above", size="footnotesize", gap=4)
    right.label((0.5, 0.97), "e_2", pos="below", size="footnotesize", gap=4)
