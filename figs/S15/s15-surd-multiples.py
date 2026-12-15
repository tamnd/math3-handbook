"""S15, Chapter 2, fig:surd-multiples.

Four squares of 1, 2, 3 and 5 grid units with their diagonals. The diagonal of the n by n square passes through n - 1
grid points inside, so it is made of n diagonals of a unit square: sqrt(2 n^2) = n sqrt(2).
"""
import math

from mhb.figlib import FULL, figure, style

SIZES = [1, 2, 3, 5]
for n in SIZES:
    assert math.isclose(math.sqrt(2 * n * n), n * math.sqrt(2))
GAP = 1.2
LAB = {1: r"\sqrt{2}", 2: r"\sqrt{8} = 2\sqrt{2}", 3: r"\sqrt{18} = 3\sqrt{2}", 5: r"\sqrt{50} = 5\sqrt{2}"}


@figure("s15-surd-multiples", size=(FULL, 1.9), alt="Four grid squares of sizes 1, 2, 3 and 5 side by side, each with its diagonal drawn. The diagonals pass through grid points, which cut them into 1, 2, 3 and 5 equal pieces.")
def multiples(c):
    x0 = 0.0
    for n in SIZES:
        for k in range(n + 1):
            c.segment((x0 + k, 0), (x0 + k, n), color="muted!50", width=style.CONSTR)
            c.segment((x0, k), (x0 + n, k), color="muted!50", width=style.CONSTR)
        c.segment((x0, 0), (x0 + n, n), color="accent", width=style.CURVE)
        for k in range(n + 1):
            c.point((x0 + k, k), color="accent", r=1.5)
        c.label((x0 + n / 2, 0), LAB[n], pos="below", size="footnotesize", gap=4)
        x0 += n + GAP
