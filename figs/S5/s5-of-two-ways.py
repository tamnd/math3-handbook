"""S5, Chapter 8, fig:of-two-ways. Two ways to find 2/3 of 12. (a) Divide first: a bar for 12 cut into 3 units of
4, two units shaded, 8. (b) Multiply first: two bars of 12 end to end make 24; under them, a bar of 24 cut into 3 equal
parts of 8, with one part shaded.

Method: (12 / 3) x 2 = 8 and (12 x 2) / 3 = 8; the program checks that both give 8, and draws both bars at one scale.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import bar_model, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

TOTAL, N, K = 12, 3, 2
assert (TOTAL // N) * K == (TOTAL * K) // N == 8
U = 0.2


@figure("s5-of-two-ways", size=(FULL, 2.0), panels=2, ratios=(1, 2), share=True, alt="Left: a bar for 12 in three parts of 4, two parts shaded, a brace reading 8. Right: two bars of 12 end to end, 24 in all, over a bar of 24 cut into three equal parts of 8, one part shaded.")
def two_ways(a, b):
    for k in (a, b):
        kid(k)
    bar_model(a, [4, 4, 4], labels=["4", "4", "4"], unit=U, h=0.7, shade={0, 1}, total="12", under=[(0, 2, "8")])
    a.caption = "divide, then multiply"
    bar_model(b, [12, 12], labels=["12", "12"], at=(0, 0.95), unit=U, h=0.7, total="24")
    bar_model(b, [8, 8, 8], labels=["8", "8", "8"], unit=U, h=0.7, shade={0}, under=[(0, 1, "8")])
    b.caption = "multiply, then divide"
