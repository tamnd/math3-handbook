"""S20, Chapter 10, fig:inf-basel (05-inf-compare.md).

The partial sums S_n of the sum of 1/k^2 for n = 1 to 20 (dark dots), the bounds 2 - 1/n (hollow dots), a dashed line
at pi^2/6 and a solid line at 2. Heights from 0.9 are drawn 2.2 units per unit.
"""
import math

from mhb.figlib import FULL, figure

S = [sum(1 / k ** 2 for k in range(1, n + 1)) for n in range(1, 21)]
B = [2 - 1 / n for n in range(1, 21)]
assert all(s <= b for s, b in zip(S, B)) and all(s < math.pi ** 2 / 6 for s in S)
SY, Y0 = 2.2, 0.9


def Y(v):
    return (v - Y0) * SY


@figure("s20-inf-basel", size=(FULL * 0.8, 2.2), aspect="auto", alt="For n from 1 to 20, dark dots show the partial sums of one over k squared, rising from 1 towards a dashed line at pi squared over 6, about 1.645. Hollow dots above them show the bounds 2 minus 1 over n, rising towards a solid line at 2.")
def basel(c):
    c.axes(0, 20.6, 0, Y(2.1), xlabel="n", ylabel="", xticks=[1, 5, 10, 15, 20],
           yticks=[Y(1), Y(1.5), Y(math.pi ** 2 / 6), Y(2)], yticklabels=["1", "1.5", r"\frac{\pi^2}{6}", "2"], zero="0.9")
    c.segment((0, Y(2)), (20.6, Y(2)), color="ink", width=0.6)
    c.segment((0, Y(math.pi ** 2 / 6)), (20.6, Y(math.pi ** 2 / 6)), color="muted", dash="dashed")
    c.points([(n, Y(b)) for n, b in enumerate(B, 1)], color="ink", hollow=True, r=1.8)
    c.points([(n, Y(s)) for n, s in enumerate(S, 1)], color="accent", r=1.8)
    c.label((14, Y(B[13])), r"2 - \tfrac1n", pos="below", size="footnotesize")
    c.label((14, Y(S[13])), r"S_n", pos="below", size="footnotesize", color="accent")
