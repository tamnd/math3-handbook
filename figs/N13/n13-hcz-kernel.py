"""N13, Chapter 4, fig:hcz-kernel. The kernel K(x) = x_1 x_2/|x|^4 in the plane.

In polar coordinates K = sin(2 phi)/(2 r^2). So the set K > c in the first quadrant is r < (sin(2 phi)/(2c))^(1/2), a loop
through 0 with its far end at the distance (2c)^(-1/2) on the diagonal. The levels are 1/4, 1, 4 and 16.
"""

import math

from mhb.figlib import FULL, figure

LEVELS = (0.25, 1, 4, 16)
B = 1.3


def K(x, y):
    return x * y / (x * x + y * y) ** 2


def loop(c, q, n=90):
    out = [(0.0, 0.0)]
    for k in range(1, n):
        p = math.pi / 2 * k / n
        r = math.sqrt(math.sin(2 * p) / (2 * c))
        out.append((r * math.cos(p + q * math.pi / 2), r * math.sin(p + q * math.pi / 2)))
    return out


for c in LEVELS:
    for q in range(4):
        assert all(abs(K(*p) - (-1) ** q * c) < 1e-9 * c for p in loop(c, q)[1:])
assert abs(sum(K(math.cos(t), math.sin(t)) for t in [2 * math.pi * k / 360 for k in range(360)])) < 1e-12

ALT = ("Nested loops through the origin in the four quadrants of the plane. They are blue in the first and third quadrant "
       "and red in the second and fourth, and darker for the smaller loops. All loops have the same shape.")


@figure("n13-hcz-kernel", size=(FULL * 0.72, 2.7), alt=ALT)
def kernel(c):
    for a, k in zip(LEVELS, (0.85, 0.65, 0.4, 0.1)):
        for q in range(4):
            c.region(loop(a, q), color=("series1", "series5")[q % 2], k=k)
    c.axes(-B, B, -B, B, xlabel="x_1", ylabel="x_2", xticks=[-1, 1], yticks=[-1, 1], over=0.12, zero="")
    for a, tex in ((0.25, r"\tfrac14"), (1, "1")):
        t = 0.5 / math.sqrt(a)
        c.label((t, t), tex, pos="above right", size="scriptsize", color="series1", gap=1)
        c.label((-t, t), "-" + tex, pos="above left", size="scriptsize", color="series5", gap=1)
