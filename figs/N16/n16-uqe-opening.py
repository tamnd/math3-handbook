"""N16, Chapter 5, fig:uqe-opening. The leading digits of the numbers 2^(n^2) for 1 <= n <= 1000 and Benford's law.

The digits come from exact integer arithmetic. The program asserts the counts in the table of the text.
"""

import math

from mhb.figlib import FULL, figure, tint

N = 1000
COUNT = [0] * 10
for n in range(1, N + 1):
    p = 1 << (n * n)
    k = int((p.bit_length() - 1) * math.log10(2)) - 1
    q = p // 10 ** max(k, 0)
    while q >= 10:
        q //= 10
    COUNT[q] += 1
assert COUNT[1:] == [303, 162, 117, 107, 81, 81, 60, 43, 46]
LAW = [0] + [math.log10(1 + 1 / d) for d in range(1, 10)]

ALT = ("A bar chart for the digits 1 to 9. The bars fall from 0.303 for the digit 1 to about 0.045 for the digits 8 "
       "and 9. A short horizontal line for Benford's law lies close to the top of each bar.")


@figure("n16-uqe-opening", size=(FULL * 0.8, 2.2), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0.4, 9.6, 0, 0.33, xlabel="d", ylabel="", xticks=[], xticklabels=[], yticks=[0.1, 0.2, 0.3],
           yticklabels=["0.1", "0.2", "0.3"], origin=(0.4, 0), zero="", over=0.0)
    for d in range(1, 10):
        h = COUNT[d] / N
        c.polygon([(d - 0.32, 0), (d + 0.32, 0), (d + 0.32, h), (d - 0.32, h)], fill=tint("accent", 0.65),
                  color="accent", width=0.5)
        c.segment((d - 0.42, LAW[d]), (d + 0.42, LAW[d]), color="ink", width=1.2)
        c.label((d, 0), str(d), pos="below", size="footnotesize")
    c.label((1.45, LAW[1]), r"\log_{10}(1 + \tfrac1d)", pos="right", size="footnotesize", gap=3)
