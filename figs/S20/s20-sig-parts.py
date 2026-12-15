"""S20, Chapter 6, fig:sig-parts (01-sig-symbol.md).

The sum sign of sum_{k=1}^{6} (2k - 1) in large type at the centre. Four arrows go from words at the sides to the
upper limit, the lower limit with the index, the sign, and the term. The sum is 36 = 6^2.
"""
from mhb.figlib import FULL, figure

assert sum(2 * k - 1 for k in range(1, 7)) == 36 == 6 ** 2


@figure("s20-sig-parts", size=(FULL * 0.8, 2.2), alt="The sum of 2k minus 1 from k = 1 to 6, written large. An arrow from the words upper limit points to the 6 above the sign. An arrow from the words index and lower limit points to k = 1 below the sign. An arrow from the words add the terms points to the sign. An arrow from the words the term for each k points to 2k minus 1.")
def parts(c):
    c.label((0, 0), r"\displaystyle\sum_{k=1}^{6} (2k - 1)", pos="center", size="LARGE", box=(3.0, 2.0))
    c.arrow((-2.6, 1.0), (-1.4, 1.0), color="muted")
    c.text((-2.6, 1.0), "upper limit", pos="left", size="small")
    c.arrow((-2.6, -1.0), (-1.9, -1.0), color="muted")
    c.text((-2.6, -1.0), "index $k$, lower limit 1", pos="left", size="small")
    c.arrow((-2.6, 0.0), (-1.9, 0.0), color="muted")
    c.text((-2.6, 0.0), "add the terms", pos="left", size="small")
    c.arrow((2.9, -1.0), (1.4, -0.4), color="muted")
    c.text((2.9, -1.0), "the term for each $k$", pos="right", size="small")
