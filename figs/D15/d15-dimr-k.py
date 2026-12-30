"""D15, Chapter 7, fig:dimr-k. The number k = ceil(4 ln n/D) of rows of part 1 of thm:dimr-jl against n, for
eps = 0.1, 0.2 and 0.5, with D = eps^2/2 - eps^3/3, for n from 10^2 to 10^9 on a logarithmic scale.

The program checks D exactly with fractions and the values of the table of the text at n = 10^3 and 10^6: 5921, 1595
and 332, and 11842, 3189 and 664.
"""

import math
from fractions import Fraction

from mhb.figlib import figure, style

EPS = [Fraction(1, 10), Fraction(1, 5), Fraction(1, 2)]
DS = [e * e / 2 - e ** 3 / 3 for e in EPS]
assert DS == [Fraction(7, 1500), Fraction(13, 750), Fraction(1, 12)]


def k(n, d):
    return math.ceil(4 * math.log(n) / float(d))


assert [k(10 ** 3, d) for d in DS] == [5921, 1595, 332]
assert [k(10 ** 6, d) for d in DS] == [11842, 3189, 664]
assert k(10 ** 9, DS[0]) == 17763
LINES = [[(t / 10, k(10 ** (t / 10), d)) for t in range(20, 91)] for d in DS]

ALT = ("A plot of the number k of rows against the number n of points, with n from 10 squared to 10 to the 9 on a "
       "logarithmic scale and k from 0 to 18000. Three straight lines rise from the left. The line for epsilon "
       "0.1 is steepest and ends near 17800. The line for 0.2 ends near 4800, and the line for 0.5 stays below "
       "1000. Dots mark the values at n equal to 10 cubed and 10 to the 6.")


@figure("d15-dimr-k", size=(4.55, 2.8), aspect="auto", alt=ALT)
def draw(c):
    c.axes(2, 9, 0, 18000, xlabel="n", ylabel="k", xticks=list(range(2, 10)),
           xticklabels=[f"10^{{{t}}}" for t in range(2, 10)], yticks=[0, 5000, 10000, 15000],
           yticklabels=["0", "5000", "10000", "15000"], origin=(2, 0), zero="", over=0.25)
    for j, (pts, e) in enumerate(zip(LINES, ["0.1", "0.2", "0.5"])):
        col = f"series{j + 1}"
        c.curve(pts, color=col, width=style.CURVE)
        c.label(pts[-1], rf"\varepsilon = {e}", pos="right", size="footnotesize", color=col, gap=2)
        for t in (3, 6):
            c.point((t, k(10 ** t, DS[j])), color=col, r=1.7)
