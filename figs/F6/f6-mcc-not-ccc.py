"""F6, Chapter 10, fig:mcc-not-ccc. The product of a quotient map with Q need not be a quotient map, in outline.

(a) The quotient map q : R → R/Z that collapses the integers to one point ∗. The space R/Z is a bouquet of circles,
one for each interval [n, n + 1]. (b) An open set U of R × Q that contains Z × Q, drawn for n = 1, 2, 3, 4. Near {n}
× Q the set U is the region |x - n| < |y - c_n| with c_n = √2 / (2n), pinched at the irrational height c_n. The set U
is a union of fibres of q × 1, but its image is not open near (∗, 0): each band |y| < δ contains points (x, y) with
|y - c_n| ≤ |x - n| < 1/4, which are outside U. The program checks with exact rational arithmetic that U contains {n}
× Q at sample heights, and finds such points outside U for δ = 1/2^k with k up to 6.
"""

import math
from fractions import Fraction as F

import numpy as np

from mhb.figlib import FULL, figure

NS = (1, 2, 3, 4)


def c2(n):
    """c_n^2 = 2 / (2n)^2, exact."""
    return F(2, (2 * n) ** 2)


def gap_sq_gt(x, y, n):
    """|y - c_n| > |x - n|, decided exactly for rational x, y (c_n is irrational, so there is no tie)."""
    d = abs(x - n)
    # |y - c| > d  ⟺  y - c > d or c - y > d  ⟺  c < y - d or c > y + d
    lo, hi = y - d, y + d
    below = lo > 0 and c2(n) < lo * lo
    above = hi < 0 or c2(n) > hi * hi
    return below or above


def in_U(x, y):
    if x < F(1, 2):
        return True
    return any(abs(x - n) < F(1, 4) and gap_sq_gt(x, y, n) for n in range(1, 200))


for n in NS:                                     # U contains {n} × Q: c_n is not rational
    for y in (F(0), F(1, 3), F(-2, 5), F(7, 10), F(1, 2 * n)):
        assert (y * 2 * n) ** 2 != 2 and in_U(F(n), y)
for k in range(1, 7):                            # each band |y| < δ meets the complement of U near some n
    delta = F(1, 2 ** k)
    n = next(m for m in range(1, 200) if c2(m) < delta * delta / 4)
    y = F(round(math.sqrt(2) / (2 * n) * 10 ** 6), 10 ** 6)      # a rational close to c_n
    x = n + abs(y - F(math.sqrt(2) / (2 * n)))
    assert abs(y) < delta and abs(x - n) < F(1, 10 ** 5)
    assert not gap_sq_gt(F(n) + F(1, 10 ** 5), y, n)             # at the distance 10^-5 the point is outside U_n
    assert not in_U(F(n) + F(1, 10 ** 5), y)

ALT = ("Left: the real line with dots at the integers 0 to 3, an arrow q down to a bouquet of circles that meet at one "
       "point marked star. Right: a plane with a shaded strip on the left of x = 1/2, and near x = 1, 2, 3, 4 shaded "
       "bow ties pinched at the heights c_1 to c_4, which shrink towards the axis y = 0. A dashed band around y = 0 "
       "marks |y| < delta.")


def bow(n, y0=-0.55, y1=1.15):
    c = math.sqrt(2) / (2 * n)
    ys = np.linspace(y0, y1, 120)
    w = [min(abs(y - c), 0.25) for y in ys]
    return [(n + wi, y) for wi, y in zip(w, ys)] + [(n - wi, y) for wi, y in zip(w[::-1], ys[::-1])]


@figure("f6-mcc-not-ccc", size=(FULL, 1.9), panels=2, alt=ALT)
def not_ccc(a, b):
    a.segment((-0.5, 1.5), (3.5, 1.5), color="ink")
    for n in range(4):
        a.point((n, 1.5), color="accent")
        a.label((n, 1.5), str(n), pos="above", size="scriptsize")
    a.arrow((1.5, 1.25), (1.5, 0.75), label="q", pos="right")
    centre = np.array([1.5, 0.15])
    for ang in (30, 90, 150, 210, 270, 330):
        u = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
        r = 0.22
        a.circle(centre + r * u, r, color="muted")
    a.point(centre, color="accent")
    a.label(centre + np.array([0.6, 0.0]), r"\ast", size="scriptsize", pos="right", color="accent")
    a.caption = r"$q \colon \mathbb{R} \to \mathbb{R}/\mathbb{Z}$"
    b.region([(-0.4, -0.55), (0.5, -0.55), (0.5, 1.15), (-0.4, 1.15)], color="accent")
    for n in NS:
        b.region(bow(n), color="accent")
        b.point((n, math.sqrt(2) / (2 * n)), hollow=True, r=1.4)
        b.label((n, -0.55), str(n), pos="below", size="scriptsize")
    b.label((1.0, math.sqrt(2) / 2), "c_1", pos="right", size="scriptsize")
    b.segment((-0.4, 0.0), (4.6, 0.0), color="muted")
    b.segment((-0.4, 0.3), (4.6, 0.3), color="ink", dash="dashed")
    b.segment((-0.4, -0.3), (4.6, -0.3), color="ink", dash="dashed")
    b.label((4.6, 0.3), r"|y| < \delta", pos="right", size="scriptsize")
    b.caption = r"the set $U \subseteq \mathbb{R} \times \mathbb{Q}$"
