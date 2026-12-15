"""N1, Chapter 16, fig:elem-leibniz-partial-sums. The partial sums of 4(1 - 1/3 + 1/5 - ...) zigzag round pi.

The point n shows 4 S_n, where S_n = 1 - 1/3 + ... + (-1)^(n-1)/(2n-1). The sums go above and below pi in turn,
and the gap shrinks like 1/n: it is never more than 4/(2n+1). The method: the program computes the sums with exact
fractions, checks that they alternate round pi, checks the bound, and checks the values 4, 2.6667, 3.4667 and
3.0418 (n = 10) quoted in the text.
"""

import math
from fractions import Fraction

from mhb.figlib import WIDE, figure, style

N = 30
S = []
acc = Fraction(0)
for n in range(1, N + 1):
    acc += Fraction((-1) ** (n - 1), 2 * n - 1)
    S.append(4 * acc)
for n, s in enumerate(S, start=1):
    assert (s > math.pi) == (n % 2 == 1)
    assert abs(float(s) - math.pi) <= 4 / (2 * n + 1)
assert [round(float(s), 4) for s in S[:3]] == [4, 2.6667, 3.4667] and round(float(S[9]), 4) == 3.0418

ALT = ("Thirty dots, one for each n from 1 to 30, at height 4 S_n. They alternate above and below a dashed "
       "horizontal line at pi, starting at 4, then 2.67, then 3.47, and close in on the line slowly. Two thin "
       "curves pi plus and minus 4/(2n+1) enclose all the dots.")


@figure("n1-leibniz-partial-sums", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def leibniz(c):
    c.axes(0, 31, 2.5, 4.1, xlabel="n", ylabel="", xticks=[1, 10, 20, 30], yticks=[2.6, 3, 3.4, 3.8],
           origin=(0, 2.5), zero="")
    c.segment((0, math.pi), (31, math.pi), color="muted", width=style.CTRL, dash="dashed")
    c.label((31, math.pi), r"\pi", pos="right", color="muted", size="footnotesize")
    c.function(lambda n: math.pi + 4 / (2 * n + 1), 1.6, 30, color="muted", width=style.CONSTR)
    c.function(lambda n: math.pi - 4 / (2 * n + 1), 2.65, 30, color="muted", width=style.CONSTR)
    c.polyline([(n, float(s)) for n, s in enumerate(S, start=1)], color="light", width=style.CONSTR)
    for n, s in enumerate(S, start=1):
        c.point((n, float(s)), color="accent", r=1.3)
