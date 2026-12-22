"""D5, Chapter 2, fig:lcod-isd. The probability that a random information set avoids the errors, n = 100, k = 50.

A uniformly random set of 50 of the 100 positions avoids e given positions with probability C(100 - e, 50)/C(100, 50).
The program computes it with exact integers for e = 0, ..., 25 and draws its logarithm to base 10. It compares with
2^(-e), the value if each error were avoided independently with probability 1/2, and checks that the exact value is
never larger. It checks the numbers that the text gives for e = 5, 10 and 20.
"""

from fractions import Fraction
from math import comb, log10

from mhb.figlib import FULL, figure

N, K = 100, 50
P = [Fraction(comb(N - e, K), comb(N, K)) for e in range(26)]
assert P[0] == 1 and P[1] == Fraction(1, 2)
assert all(p <= Fraction(1, 2**e) for e, p in enumerate(P))
assert 0.0280 < P[5] < 0.0282 and 5.92e-4 < P[10] < 5.94e-4 and 8.78e-8 < P[20] < 8.80e-8

ALT = ("A plot of a probability on a logarithmic axis from 1 down to 10 to the minus 11 against the number of errors "
       "e from 0 to 25. Dots start at 1 for e = 0 and fall in a curve that bends down, to about 0.0006 at e = 10 and "
       "about 9 times 10 to the minus 8 at e = 20. A dashed straight line for 2 to the minus e lies above the dots.")


@figure("d5-lcod-isd", size=(FULL, 2.5), aspect="auto", alt=ALT)
def isd(c):
    ys = [0, -2, -4, -6, -8, -10]
    c.axes(0, 25.5, -11, 0.3, xlabel="", ylabel="", xticks=(), yticks=ys,
           yticklabels=["1"] + [f"10^{{{y}}}" for y in ys[1:]], zero="", origin=(0, -11), over=0.4)
    for e in (0, 5, 10, 15, 20, 25):
        c.tick((e, -11), (0, 1))
        c.label((e, -11), str(e), pos="below", size="footnotesize", gap=3)
        c.segment((e, -11), (e, 0), color="light", width=0.4)
    for y in ys:
        c.segment((0, y), (25, y), color="light", width=0.4)
    c.segment((0, 0), (25, -25 * log10(2)), color="series2", dash="dashed", width=0.9)
    c.points([(e, log10(p)) for e, p in enumerate(P)], color="series1", r=1.6)
    c.label((18, -18 * log10(2)), "2^{-e}", pos="above right", size="footnotesize", color="series2")
    c.label((13.2, -5.9), r"\binom{100 - e}{50} \Big/ \binom{100}{50}", pos="below left", size="footnotesize", color="series1")
    c.label((25.9, -11), "e", pos="right", size="footnotesize")
