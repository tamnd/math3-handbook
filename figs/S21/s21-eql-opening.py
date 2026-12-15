"""S21, Chapter 7, fig:eql-opening (index.md).

The birthday curve: the probability p_n that at least two of n people share a birthday, for n = 1 to 60, with 365
equally likely days. p_22 < 1/2 < p_23, p_23 is about 0.507, p_30 about 0.706 and p_57 more than 0.99.
"""
from mhb.figlib import FULL, figure


def p(n):
    q = 1.0
    for k in range(n):
        q *= (365 - k) / 365
    return 1 - q


ps = {n: p(n) for n in range(1, 61)}
assert ps[22] < 0.5 < ps[23] and round(ps[23], 3) == 0.507 and round(ps[30], 3) == 0.706 and ps[57] > 0.99
SY = 30  # one unit of probability is drawn as 30 units, to match the n axis


@figure("s21-eql-opening", size=(FULL * 0.85, 2.3), alt="A graph of the probability of a shared birthday against the size of the group, from 1 to 60. The dots rise slowly, then fast, then level off near 1. A dashed line at one half meets the dots between 22 and 23 people. The dot for 23 people is marked at 0.507.")
def opening(c):
    c.axes(0, 61, 0, SY, xlabel="n", ylabel="", xticks=[10, 23, 30, 40, 50, 60],
           yticks=[0, SY / 2, SY], yticklabels=["0", r"\tfrac{1}{2}", "1"], zero="")
    c.helper((0, SY / 2), (60, SY / 2))
    c.helper((23, 0), (23, SY * ps[23]))
    for n in range(1, 61):
        c.point((n, SY * ps[n]), color="series1" if n != 23 else "series2", r=1.4 if n != 23 else 2.4)
    c.label((23, SY * ps[23]), r"p_{23} \approx 0.507", pos="above left", size="footnotesize")
