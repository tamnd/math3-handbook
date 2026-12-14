"""N1, Chapter 2, fig:seq-nth-root-n. The sequence n^(1/n) tends to 1.

The points (n, n^(1/n)) for n = 1 to 50. The sequence rises from 1 to its largest value 3^(1/3), about 1.442, at
n = 3 and then falls toward 1. The dashed curve is the bound 1 + sqrt(2/(n - 1)) from the binomial theorem, for
n >= 2. The method: the program checks the bound and the place of the largest term for n up to 5000.
"""

import math

from mhb.figlib import FULL, figure, style

NMAX = 50


def a(n):
    return n ** (1 / n)


assert all(1 <= a(n) <= 1 + math.sqrt(2 / (n - 1)) for n in range(2, 5001))
assert max(range(1, 5001), key=a) == 3 and abs(a(3) - 1.44225) < 1e-5

ALT = ("A plot over n = 1 to 50. The points start at 1, rise to about 1.44 at n = 3 and then fall slowly toward the "
       "dashed horizontal line at height 1. A dashed curve above them, the bound 1 plus the square root of 2/(n-1), "
       "falls toward 1 too.")


@figure("n1-nth-root-n", size=(FULL, 2.1), aspect="auto", alt=ALT)
def nth_root(c):
    c.axes(0, NMAX + 0.5, 0.8, 2.1, xlabel="n", ylabel="", xticks=[1, 10, 20, 30, 40, 50], yticks=[1, 1.5, 2],
           origin=(0, 0.8))
    c.segment((0, 1), (NMAX + 0.5, 1), color="muted", width=style.CTRL, dash="dashed")
    c.function(lambda x: 1 + math.sqrt(2 / (x - 1)), 3, NMAX + 0.5, color="accent", width=style.CTRL, dash="dashed")
    for n in range(1, NMAX + 1):
        c.point((n, a(n)), r=1.4)
    c.label((3, a(3)), r"\sqrt[3]{3}", pos="above", size="footnotesize", gap=3)
    c.label((14, 1 + math.sqrt(2 / 13)), r"1 + \sqrt{2/(n-1)}", pos="above right", color="accent",
            size="footnotesize", gap=2)
