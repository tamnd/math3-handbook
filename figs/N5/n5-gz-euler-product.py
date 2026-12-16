"""N5, Chapter 12, fig:gz-euler-product.

The partial Euler products prod over primes p <= x of 1/(1 - p^{-2}) (accent) and the partial sums of 1/n^2 for
n <= x (ink, dashed) for 1 <= x <= 60, against the limit pi^2/6 = 1.6449. The product jumps only at primes and lies
above the sum. At x = 60 the product is 1.6396 and the sum is 1.6284.

The method: the program computes both step functions exactly in floating point and checks the values quoted and
that the product is at least the sum and at most pi^2/6 for every x.
"""

import math

from mhb.figlib import FULL, figure

PRIMES = [p for p in range(2, 61) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
Z2 = math.pi ** 2 / 6
PROD, SUM = [], []
pr, sm = 1.0, 0.0
for n in range(1, 61):
    sm += 1 / n ** 2
    if n in PRIMES:
        pr /= 1 - n ** -2
    PROD.append(pr)
    SUM.append(sm)
    assert sm <= pr <= Z2
assert round(PROD[-1], 4) == 1.6396 and round(SUM[-1], 4) == 1.6284 and round(Z2, 4) == 1.6449


def steps(vals):
    pts = []
    for n, v in enumerate(vals, start=1):
        pts += [(n, v), (n + 1, v)]
    return pts[:-1]


ALT = ("Two increasing step functions over the interval from 1 to 60 that approach a horizontal dashed line at "
       "1.645. The upper one, the Euler product, jumps at the primes; the lower one, the partial sum, jumps at "
       "every integer.")


@figure("n5-gz-euler-product", size=(FULL * 0.62, 1.55), aspect="auto", alt=ALT)
def euler_product(c):
    c.axes(0, 60, 1, 1.7, xlabel="x", ylabel="", xticks=[10, 20, 30, 40, 50, 60], yticks=[1.2, 1.4],
           origin=(0, 1), zero="")
    c.segment((0, Z2), (60, Z2), color="muted", dash="dashed")
    c.curve(steps(PROD), color="accent")
    c.curve(steps(SUM), color="ink", dash="dashed")
    c.label((0, Z2), r"\pi^2/6", pos="left", size="footnotesize")
