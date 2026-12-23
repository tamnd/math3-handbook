"""N16, Chapter 7, fig:kpm-spectral-measure. The spectral measure of 1_[1] - 1/6 on a Markov shift.

Left: the coefficients (5/36) 0.4^|n|. Right: the density (5/36) 0.84 / (1.16 - 0.8 cos 2 pi x). The program asserts
the coefficients from the powers of the matrix, and again as integrals of the density.
"""

import math

from mhb.figlib import FULL, figure, tint

P = ((0.9, 0.1), (0.5, 0.5))
PI = (5 / 6, 1 / 6)


def power(n):
    m = ((1.0, 0.0), (0.0, 1.0))
    for _ in range(n):
        m = tuple(tuple(sum(m[i][k] * P[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return m


def density(x):
    return 5 / 36 * 0.84 / (1.16 - 0.8 * math.cos(2 * math.pi * x))


COEF = [PI[1] * power(n)[1][1] - PI[1] ** 2 for n in range(9)]
for n, c in enumerate(COEF):
    assert abs(c - 5 / 36 * 0.4 ** n) < 1e-12
    s = sum(density(j / 512) * math.cos(2 * math.pi * n * j / 512) for j in range(512)) / 512
    assert abs(s - c) < 1e-12
assert abs(density(0) - 0.3241) < 5e-5 and abs(density(0.5) - 0.0595) < 5e-5

ALT = ("Left, bars over the integers from -8 to 8: the highest is 5/36 at 0 and they fall fast on both sides. Right, a "
       "smooth curve over the interval from 0 to 1 with the height 0.32 at both ends and 0.06 in the middle, and a "
       "dashed line at the height 5/36.")


@figure("n16-kpm-spectral-measure", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def measure(left, right):
    left.axes(-8.7, 8.7, 0, 0.155, xlabel="n", ylabel=r"\hat\sigma_f(n)", xticks=[-8, -4, 0, 4, 8],
              xticklabels=["-8", "-4", "0", "4", "8"], yticks=[0.05, 0.1], yticklabels=["0.05", "0.10"],
              origin=(-8.7, 0), zero="", over=0.0)
    for n in range(-8, 9):
        h = COEF[abs(n)]
        left.segment((n, 0), (n, h), color="accent", width=1.4)
        left.point((n, h), color="accent", r=1.6)
    right.axes(0, 1.03, 0, 0.36, xlabel="x", ylabel="", xticks=[0.5, 1], xticklabels=[r"\tfrac12", "1"],
               yticks=[0.1, 0.2, 0.3], yticklabels=["0.1", "0.2", "0.3"], origin=(0, 0), zero="0", over=0.0)
    run = [(j / 100, density(j / 100)) for j in range(101)]
    right.polygon([(0, 0)] + run + [(1, 0)], fill=tint("accent", 0.85), color=None)
    right.polyline(run, color="accent", width=1.2)
    right.segment((0, 5 / 36), (1, 5 / 36), color="muted", width=0.8, dash="dashed")
    right.label((0.5, 5 / 36), r"\tfrac{5}{36}", pos="above", size="footnotesize", gap=3)
