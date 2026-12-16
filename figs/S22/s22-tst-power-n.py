"""S22, Chapter 10, fig:tst-power-n (05-tst-errors.md).

The power of the one-sided test of H0: p = 0.5 at the level 0.05 when the true p is 0.6, as a function of the
number n of tosses: 1 - Phi((0.5 + 1.645 sqrt(0.25/n) - 0.6) / sqrt(0.24/n)). It is 0.64 at n = 100, 0.89 at
n = 200 and 0.99 at n = 400.
"""
import math

from mhb.figlib import FULL, figure
from s22_infer_draw import Phi


def pw(n):
    return 1 - Phi((0.5 + 1.645 * math.sqrt(0.25 / n) - 0.6) / math.sqrt(0.24 / n))


assert [round(pw(n), 2) for n in (100, 200, 400)] == [0.64, 0.89, 0.99]


@figure("s22-tst-power-n", size=(FULL, 1.9), aspect="auto", alt="A rising curve of the power against the number of tosses n from 10 to 400. It starts near 0.15, passes 0.64 at n = 100 and 0.89 at n = 200, and is 0.99 at n = 400. The three points are marked.")
def power_n(c):
    c.axes(0, 410, 0, 1.05, xticks=[0, 100, 200, 300, 400], yticks=[0, 0.5, 1], xlabel="n", ylabel=r"\text{power}",
           origin=(0, 0), zero="", over=0.04)
    c.segment((0, 1), (410, 1), color="light", dash="dashed")
    c.function(pw, 10, 400, n=200, color="accent", width=1.1)
    for n in (100, 200, 400):
        c.point((n, pw(n)), color="ink", r=2.0)
        c.label((n, pw(n)), f"{pw(n):.2f}", pos="below right", size="footnotesize", math=False)
