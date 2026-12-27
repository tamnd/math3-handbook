"""P5, Chapter 8, fig:cnvs-weak. The two lower bounds for the errors above capacity.

The number r = R/C goes from 1 to 3. The bound for blocks is 1 - 1/r. The bound for bits is the number b between 0 and
1/2 with h(b) = 1 - 1/r, computed by halving an interval. The program checks the values of the chapter for the noise
0.1 with the rates 0.6 and 0.75.
"""

import numpy as np

from mhb.figlib import WIDE, figure


def h(p):
    return 0.0 if p in (0.0, 1.0) else float(-p * np.log2(p) - (1 - p) * np.log2(1 - p))


def bits(r):
    low, high = 0.0, 0.5
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if h(mid) < 1 - 1 / r else (low, mid)
    return (low + high) / 2


C = 1 - h(0.1)
assert np.allclose([1 - C / 0.6, 1 - C / 0.75], [0.115, 0.292], atol=6e-4)
assert np.allclose([bits(0.6 / C), bits(0.75 / C)], [0.0154, 0.0513], atol=6e-5)
GRID = np.linspace(1, 3, 121)
assert all(bits(r) < 1 - 1 / r for r in GRID[1:])

ALT = ("Two graphs over the rate as a multiple of the capacity, from 1 to 3. Both start at 0 over 1 and rise. The "
       "graph 1 minus C over R rises to 0.67. The graph of the bound for bits stays far below it and reaches 0.17.")


@figure("p5-cnvs-weak", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def weak(c):
    c.axes(1, 3, 0, 0.7, xlabel="R/C", ylabel="", xticks=[1, 1.5, 2, 2.5, 3], yticks=[0.2, 0.4, 0.6], origin=(1, 0),
           over=0.07, zero="")
    c.curve([(r, 1 - 1 / r) for r in GRID])
    c.curve([(r, bits(r)) for r in GRID], color="ink", width=1.0)
    c.label((1.9, 1 - 1 / 1.9), "1 - \\frac{C}{R}", pos="above left", size="footnotesize", gap=4, color="accent")
    c.label((2.2, bits(2.2)), "b_0", pos="above left", size="footnotesize", gap=4)
