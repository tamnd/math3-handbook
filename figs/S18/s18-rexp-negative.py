"""S18, Chapter 3, fig:rexp-negative (04-rexp-bases.md).

The points (p/q, (-2)^(p/q)) for p/q in lowest terms, 0 <= p/q <= 2, q in {1, 3, 5, 7, 9}. With q odd the real q-th
root exists and (-2)^(p/q) = (-1)^p 2^(p/q): above the axis for p even (dots), below for p odd (rings). The dashed
curves are y = 2^x and y = -2^x.
"""
import math
from fractions import Fraction

from mhb.figlib import FULL, figure

fr = sorted({Fraction(p, q) for q in (1, 3, 5, 7, 9) for p in range(0, 2 * q + 1)})
assert all(f.denominator % 2 == 1 for f in fr)


def neg2(f: Fraction) -> float:
    root = -(2 ** (1 / f.denominator))            # the real q-th root of -2, q odd
    assert abs(root ** f.denominator + 2) < 1e-9
    return root ** f.numerator


pts = [(float(f), neg2(f), f.numerator % 2 == 0) for f in fr]
assert all((y > 0) == even and abs(abs(y) - 2 ** x) < 1e-9 for x, y, even in pts)
assert (1.0, -2.0, False) in [(x, round(y, 9), e) for x, y, e in pts]
assert len(pts) == 39


@figure("s18-rexp-negative", size=(FULL, 2.9), aspect="auto", alt="Points scattered on two dashed curves, y = 2 to the x above the x-axis and its mirror image y = minus 2 to the x below it, for x from 0 to 2. Filled dots, for fractions with an even numerator, lie on the upper curve; rings, for an odd numerator, lie on the lower curve. The two kinds alternate, so no single curve joins them.")
def negative(c):
    c.axes(-0.1, 2.2, -4.3, 4.3, xticks=[0.5, 1, 1.5, 2], yticks=[-4, -2, 2, 4])
    c.function(lambda x: 2 ** x, 0, 2, n=201, color="muted", dash="dashed")
    c.function(lambda x: -(2 ** x), 0, 2, n=201, color="muted", dash="dashed")
    for x, y, even in pts:
        c.point((x, y), color="accent", hollow=not even, r=1.7 if even else 2.0)
    c.label((2, 4), "y = 2^x", pos="right", color="muted")
    c.label((2, -4), "y = -2^x", pos="right", color="muted")
