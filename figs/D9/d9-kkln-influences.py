"""D9, Chapter 7, fig:kkln-influences. The largest influence of Tribes_{w, s_w} for w = 3, ..., 14 (filled dots) and
of Maj_n for n = 2^k + 1, k = 1, ..., 17 (hollow dots), against n, on logarithmic scales, with the lines 1/n
(dashed, the bound of Poincare for a balanced function) and ln n / n (solid).

The tribes values are exact: s_w is the largest s with (1 - 2^-w)^s >= 1/2, and Inf_i = 2^(1-w) (1 - 2^-w)^(s-1).
The majority values are binom(n-1, (n-1)/2) / 2^(n-1), computed with exact integers. The program checks that the
tribes stay between 0.74 and 0.82 times ln n / n, that the majority stays within 1 and 1.09 times sqrt(2/(pi n)),
and the numbers of w = 10 quoted in the text.
"""

import math
from fractions import Fraction

from mhb.figlib import figure, style


def s_w(w):
    q = Fraction(2 ** w - 1, 2 ** w)
    s = 1
    while q ** (s + 1) >= Fraction(1, 2):
        s += 1
    return s


def tribes(w):
    s = s_w(w)
    q = 1 - 2.0 ** -w
    return w * s, 2 * 2.0 ** -w * q ** (s - 1)


def majority(n):
    return math.comb(n - 1, (n - 1) // 2) / 2 ** (n - 1)


TRIBES = [tribes(w) for w in range(3, 15)]
MAJ = [(2 ** k + 1, majority(2 ** k + 1)) for k in range(1, 18)]
assert s_w(10) == 709 and abs(tribes(10)[1] - 0.0009779) < 5e-8
ratios = [inf / (math.log(n) / n) for n, inf in TRIBES]
assert 0.74 < min(ratios) and max(ratios) < 0.82
mr = [inf / math.sqrt(2 / (math.pi * n)) for n, inf in MAJ]
assert all(1 <= r < 1.09 for r in mr)
assert all(inf > 1 / n for n, inf in TRIBES)

LO, HI = math.log10(3), 5.6
GRID = [LO + (HI - LO) * i / 200 for i in range(201)]
TICKX = [1, 2, 3, 4, 5]
TICKY = [-5, -4, -3, -2, -1, 0]

ALT = ("Two rows of dots and two lines on logarithmic scales. The horizontal axis is the number n of bits from 3 "
       "to about 4 times 10 to the 5, the vertical axis is the largest influence from about 3 times 10 to the -6 up to 1. The "
       "dashed line 1 over n is the lowest. The solid line ln n over n starts close to it and is more than ten times higher at the right end. The filled dots of "
       "tribes lie a little below the solid line and follow it. The hollow dots of the majority fall much more "
       "slowly and lie far above both lines on the right.")


@figure("d9-kkln-influences", size=(3.8, 2.6), aspect="auto", alt=ALT)
def influences(c):
    c.axes(LO, HI, -5.5, 0, xlabel=r"n", ylabel=r"\operatorname{MaxInf}", xticks=TICKX, yticks=TICKY,
           xticklabels=["10^{%d}" % k for k in TICKX],
           yticklabels=["10^{%d}" % k if k else "1" for k in TICKY], over=0.3, origin=(LO, -5.5), zero="")
    c.curve([(u, -u) for u in GRID if u <= 5.5], color="series2", width=style.CURVE, dash="dashed")
    c.curve([(u, math.log10(math.log(10 ** u)) - u) for u in GRID], color="series1", width=style.CURVE)
    for n, inf in TRIBES:
        c.point((math.log10(n), math.log10(inf)))
    for n, inf in MAJ:
        c.point((math.log10(n), math.log10(inf)), hollow=True)
    c.label((4.4, -4.4 - 0.05), r"1/n", pos="below left", size="footnotesize", halo=True)
    c.label((4.8, math.log10(math.log(10 ** 4.8)) - 4.8 + 0.1), r"\ln n / n", pos="above right",
            size="footnotesize", halo=True)
    c.label((4.2, math.log10(majority(2 ** 14 + 1)) + 0.1), r"\mathrm{Maj}_n", pos="above", size="footnotesize",
            halo=True)
    c.label((5.2, math.log10(tribes(14)[1]) - 0.2), r"\mathrm{Tribes}", pos="below", size="footnotesize", halo=True)
