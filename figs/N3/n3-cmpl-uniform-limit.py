"""N3, Chapter 3, fig:cmpl-uniform-limit.

A uniformly Cauchy sequence: the partial sums f_n(x) = sum_{k <= n} sin(kx)/k^2 on [0, 2 pi]. The band of half width
epsilon = 1/3 about f_3 is shaded. The later sums f_6 and f_40 stay inside the band, and so does the limit.

The method: |f_n(x) - f_3(x)| <= sum_{k > 3} 1/k^2 < 1/3 for all n > 3. The program checks this on a grid for
n = 6, 40 and 400.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def fn(n):
    return lambda x: sum(math.sin(k * x) / k ** 2 for k in range(1, n + 1))


EPS = 1 / 3
XS = np.linspace(0, 2 * math.pi, 400)
F3 = fn(3)
for n in (6, 40, 400):
    g = fn(n)
    assert max(abs(g(x) - F3(x)) for x in XS) < EPS
ALT = ("Axes with x from 0 to 2 pi. A shaded band of half width 1/3 follows the wavy graph of f_3. Two more graphs, "
       "f_6 and f_40, lie inside the band and almost on top of each other.")


@figure("n3-cmpl-uniform-limit", size=(FULL, 2.0), alt=ALT)
def band(c):
    c.view(-0.4, 7.5, -1.75, 1.75)
    up = [(x, F3(x) + EPS) for x in XS]
    lo = [(x, F3(x) - EPS) for x in XS[::-1]]
    c.region(up + lo, color="series1")
    c.axes(0, 2 * math.pi + 0.7, -1.4, 1.4, xticks=(math.pi, 2 * math.pi), yticks=(-1, 1),
           xticklabels=(r"\pi", ""), over=0.2)
    # The curves cross the axis at 2 pi, so its tick label sits below right of the tick.
    c.label((2 * math.pi, 0), r"2\pi", pos="below right", size="footnotesize")
    c.curve([(x, F3(x)) for x in XS], color="series1", width=1.1)
    c.curve([(x, fn(6)(x)) for x in XS], color="series2", width=0.8)
    c.curve([(x, fn(40)(x)) for x in XS], color="series3", width=0.8, dash="dashed")
    c.label((0.75, F3(0.75) + EPS), "f_3 + \\varepsilon", pos="above", size="footnotesize", color="series1")
    c.label((4.4, fn(40)(4.4)), "f_{40}", pos="below", size="footnotesize", color="series3")
    c.label((5.3, fn(6)(5.3) + 0.02), "f_6", pos="above right", size="footnotesize", color="series2")
