"""N16, Chapter 10, fig:edc-disjoint. Joinings of an irrational rotation with itself, and with a weakly mixing map.

Left: the lines x' = x + c on the torus for c = 0, 1/4, 5/8. The program asserts that 1000 steps of R x R with the
angle sqrt(2) - 1 keep each line up to rounding. Right: the product measure, a uniform shade.
"""

import math

from mhb.figlib import FULL, figure, tint

A = math.sqrt(2) - 1
CS = [(0.0, r"\lambda_0"), (0.25, r"\lambda_{1/4}"), (0.625, r"\lambda_{5/8}")]
for c, _ in CS:
    x, y = 0.0, c
    for _ in range(1000):
        x, y = (x + A) % 1, (y + A) % 1
    d = (y - x - c) % 1
    assert min(d, 1 - d) < 1e-9

ALT = ("Two unit squares. Left, three lines of slope 1 that go on at the lower side when they reach the upper side. "
       "Right, a square with one uniform shade.")


@figure("n16-edc-disjoint", size=(FULL * 0.95, 2.4), panels=2, share=False, alt=ALT)
def disjoint(left, right):
    right.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], fill=tint("accent", 0.7), color=None)
    for p in (left, right):
        p.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.6)
        p.label((0.5, 0), "x", pos="below", size="footnotesize", gap=4)
    left.label((0, 0.5), "x'", pos="left", size="footnotesize", gap=4)
    right.label((0, 0.5), "y", pos="left", size="footnotesize", gap=4)
    for c, name in CS:
        left.segment((0, c), (1 - c, 1), color="accent", width=1.0)
        if c:
            left.segment((1 - c, 0), (1, c), color="accent", width=1.0)
        left.label((1 - c, 1), name, pos="above", size="footnotesize", gap=4)
    right.label((0.5, 1), r"m \times \nu", pos="above", size="footnotesize", gap=4)
