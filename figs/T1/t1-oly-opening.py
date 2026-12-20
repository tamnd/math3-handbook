"""T1, Chapter 12, fig:oly-opening. Vieta jumps on the hyperbola a^2 - 4ab + b^2 = 4.

The pairs of non-negative integers with (a^2 + b^2)/(ab + 1) = 4 lie on the curve a^2 - 4ab + b^2 = 4, whose part in
the first quadrant has two branches, b = 2a + sqrt(3a^2 + 4) and b = 2a - sqrt(3a^2 + 4). For a fixed a the two
values of b are the roots of b^2 - 4ab + (a^2 - 4) = 0, with sum 4a. A jump replaces one root by the other. From
(30, 8) the jumps go to (2, 8) and then to (2, 0), and from (8, 30) to (8, 2) and to (0, 2). The quotient stays 4,
and 4 = 2^2. The program checks that every point lies on the curve and that the pairs with a, b <= 32 on the curve
are exactly these six.
"""

import math

from mhb.figlib import FULL, figure

K = 4
CHAIN = [(30, 8), (2, 8), (2, 0)]
MIRROR = [(b, a) for a, b in CHAIN]
assert all(a * a - K * a * b + b * b == K for a, b in CHAIN + MIRROR)
assert {(a, b) for a in range(33) for b in range(33) if a * a - K * a * b + b * b == K} == set(CHAIN + MIRROR)

ALT = ("Axes a and b from 0 to 32 with the two branches of the hyperbola a squared minus 4ab plus b squared equals 4 "
       "in the first quadrant. Arrows run from the point (30, 8) left to (2, 8) and down to (2, 0), and in the "
       "mirror image from (8, 30) down to (8, 2) and left to (0, 2).")


@figure("t1-oly-opening", size=(FULL * 0.55, FULL * 0.55), alt=ALT)
def plot(c):
    c.axes(0, 32, 0, 32, xlabel="a", ylabel="b", xticks=[0, 8, 16, 24, 32], yticks=[8, 16, 24, 32], over=1.5)
    up = [(a / 10, 2 * a / 10 + math.sqrt(3 * a * a / 100 + 4)) for a in range(0, 101)]
    c.curve([p for p in up if p[1] <= 32], color="ink", width=0.6)
    lo = [(2 + t / 10, 2 * (2 + t / 10) - math.sqrt(3 * (2 + t / 10) ** 2 + 4)) for t in range(0, 301)]
    c.curve([p for p in lo if p[1] <= 32], color="ink", width=0.6)
    for ch, col in ((CHAIN, "series1"), (MIRROR, "series2")):
        for p, q in zip(ch, ch[1:]):
            c.arrow(p, q, color=col, width=0.8)
        for p in ch:
            c.point(p, color=col, r=1.6)
    for p, pos in [((30, 8), "below"), ((2, 8), "below right"), ((2, 0), "below"), ((8, 30), "right"),
                   ((8, 2), "above left"), ((0, 2), "above left")]:
        c.label(p, f"({p[0]}, {p[1]})", pos=pos, size="scriptsize", math=False)
