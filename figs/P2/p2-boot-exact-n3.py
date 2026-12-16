"""P2, Chapter 9, fig:boot-exact-n3 (02-boot-idea.md). The ten resamples of the data 1, 2, 6 and the law of their mean.

The resamples of three distinct points, as multisets, are the 10 count vectors (m_1, m_2, m_3) with sum 3, and a count
vector has the probability 3!/(m_1! m_2! m_3! 3^3). Each stem stands at the mean of a resample, with the height of
its probability, and carries the resample as a label. The program checks that there are 10 resamples, that the
probabilities add to 1, and that the bootstrap mean has the mean 3 and the variance sigma-hat^2/3 = 14/9.
"""

from fractions import Fraction as Fr
from itertools import combinations_with_replacement
from math import factorial

from mhb.figlib import FULL, figure, style

X = (1, 2, 6)
RES = []
for r in combinations_with_replacement(range(3), 3):
    m = [r.count(i) for i in range(3)]
    p = Fr(factorial(3), factorial(m[0]) * factorial(m[1]) * factorial(m[2]) * 27)
    RES.append((Fr(sum(X[i] for i in r), 3), p, "".join(str(X[i]) for i in r)))
assert len(RES) == 10 and sum(p for _, p, _ in RES) == 1
M1 = sum(v * p for v, p, _ in RES)
assert M1 == 3 and sum(v * v * p for v, p, _ in RES) - M1 ** 2 == Fr(14, 9)

ALT = ("A stem plot on a scale from 1 to 6. Ten stems stand at the means of the ten resamples of the data 1, 2, 6. "
       "The tallest stem, of height 6 over 27, is at 3, for the resample 1 2 6. Six stems of height 3 over 27 stand at "
       "4/3, 5/3, 8/3, 10/3, 13/3 and 14/3, and three stems of height 1 over 27 at 1, 2 and 6. Each stem is labelled "
       "with its resample.")


@figure("p2-boot-exact-n3", size=(FULL, 1.9), aspect="auto", alt=ALT)
def exact(a):
    a.axes(0.6, 6.4, 0, 7.6, xlabel=r"\bar x^*", ylabel=r"27\,P^*", xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 3, 6],
           origin=(0.6, 0), zero="")
    for v, p, lab in RES:
        h = float(27 * p)
        a.segment((float(v), 0), (float(v), h), color="accent", width=style.CURVE)
        a.point((float(v), h), color="accent", r=1.6)
        a.label((float(v), h), lab, pos="above", size="scriptsize", math=False)
