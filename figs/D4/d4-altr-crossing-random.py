"""D4, Chapter 2, fig:altr-crossing-random. Two lower bounds for the crossing number of K_n, against Hill's count.

Hill's count is H(n) = (1/4) floor(n/2) floor((n-1)/2) floor((n-2)/2) floor((n-3)/2). The solid curve is the crossing
lemma bound n (n - 1)^3 / 512 divided by H(n), and the dashed curve is the Euler bound m - 3n + 6 with m = C(n, 2),
divided by H(n), for 9 <= n <= 80. The method: the program computes both ratios with fractions, checks that the lemma
ratio stays above 1/8 and is within 0.01 of 1/8 at n = 80, and that the Euler ratio is below 0.02 at n = 80.
"""

from fractions import Fraction as F
from math import comb

from mhb.figlib import WIDE, figure, style


def hill(n):
    return F((n // 2) * ((n - 1) // 2) * ((n - 2) // 2) * ((n - 3) // 2), 4)


def lemma(n):
    return F(n * (n - 1) ** 3, 512) / hill(n)


def euler(n):
    return (comb(n, 2) - 3 * n + 6) / hill(n)


NS = range(9, 81)
assert all(lemma(n) > F(1, 8) for n in NS) and lemma(80) - F(1, 8) < F(1, 100)
assert euler(80) < F(2, 100) and euler(9) < F(1, 2)

ALT = ("A plot against n from 9 to 80 of two ratios to Hill's count. The solid curve starts at 0.25 and falls toward a "
       "dotted level line at 1/8. The dashed curve starts at about 0.42 and falls toward 0.")


@figure("d4-altr-crossing-random", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def crossing_random(c):
    c.axes(0, 84, 0, 0.45, xlabel="n", ylabel="", xticks=[20, 40, 60, 80], yticks=[0.125, 0.25],
           yticklabels=["1/8", "1/4"])
    c.segment((0, 0.125), (84, 0.125), color="muted", width=style.CTRL, dash="dotted")
    c.curve([(n, float(lemma(n))) for n in NS])
    c.curve([(n, float(euler(n))) for n in NS], color="muted", width=style.VECTOR, dash="dashed")
