"""F14, Chapter 12, fig:dlgn-growth. The sum of the numbers f^lambda and the root of n! against 2^n and 3^n.

The sums are computed from the hook lengths. The program checks the first values, the bound, and that the root of n! is
above N^n for the first time at n = 9 and at n = 22.
"""

from math import factorial, log10, prod

import numpy as np

from mhb.figlib import FULL, figure, style

TOP = 24


def shapes(n, m):
    if n == 0:
        yield ()
    for r in range(min(n, m), 0, -1):
        for s in shapes(n - r, r):
            yield (r,) + s


def f(s):
    h = prod(s[i] - j + sum(r > j for r in s[i + 1:]) for i in range(len(s)) for j in range(s[i]))
    return factorial(sum(s)) // h


SUMS = [sum(f(s) for s in shapes(n, n)) for n in range(TOP + 1)]
assert SUMS[1:10] == [1, 2, 4, 10, 26, 76, 232, 764, 2620]
assert all(SUMS[n] ** 2 >= factorial(n) for n in range(TOP + 1))
for N, first in ((2, 9), (3, 22)):
    assert [factorial(n) > N ** (2 * n) for n in range(1, TOP + 1)] == [n >= first for n in range(1, TOP + 1)]

ALT = ("A graph with n from 0 to 24 on the horizontal axis and a logarithmic vertical axis from 1 to 10 to the power "
       "13. Two straight lines show 2 to the n and 3 to the n. The curve of the square root of n factorial bends up. "
       "It passes the lower line at n = 9 and the upper line at n = 22. The points of the sum of the numbers f lie "
       "above the curve from n = 2 on, and pass the lines earlier.")
SX, SY = 0.34, 0.3                                     # the units of the canvas for one step of n and one power of 10


@figure("f14-dlgn-growth", size=(FULL, 2.6), alt=ALT)
def draw(a):
    def p(n, v):
        return SX * n, SY * v

    a.path([p(0, 0), p(TOP + 0.8, 0)], color="muted", width=style.AXIS, arrow="->")
    a.path([p(0, 0), p(0, 13.6)], color="muted", width=style.AXIS, arrow="->")
    for n in range(0, TOP + 1, 4):
        a.tick(p(n, 0), (0, 1))
        a.label(p(n, 0), str(n), pos="below", size="footnotesize")
    for v in range(0, 13, 4):
        a.tick(p(0, v), (1, 0))
        a.label(p(0, v), f"10^{{{v}}}" if v else "1", pos="left", size="footnotesize")
    a.label(p(TOP + 0.8, 0), "n", pos="right", size="small")
    for N, dash in ((2, "dashed"), (3, "dash dot")):
        a.path([p(0, 0), p(TOP, TOP * log10(N))], color="ink", width=style.VECTOR, dash=dash)
        a.label(p(TOP, TOP * log10(N)), f"{N}^n", pos="right", size="small")
    ns = np.arange(0, TOP + 1)
    a.path([p(n, log10(factorial(int(n))) / 2) for n in ns], color="accent", width=style.CURVE)
    a.label(p(18, log10(factorial(18)) / 2), r"\sqrt{n!}", pos="below right", size="small", color="accent")
    for n in range(1, TOP + 1):
        a.point(p(n, log10(SUMS[n])), color="accent", size=1.8)
    a.label(p(17, log10(SUMS[17])), r"\sum_\lambda f^\lambda", pos="above left", size="small", color="accent")
    for N, n in ((2, 9), (3, 22)):
        v = log10(factorial(n)) / 2
        a.path([p(n, 0), p(n, v)], color="muted", width=style.CONSTR, dash="dashed")
        a.label(p(n, 0), str(n), pos="below", size="footnotesize", color="accent")
