"""N13, Chapter 7, fig:hbm-paraproduct. The three parts of a product.

Left: the pairs (j, k) with 0 <= j, k <= 8. Right: for n = 2 and j = 0 the frequencies of a term. The transform of the first factor lives
in 1/2 <= |xi| <= 2. If the second factor has |xi| <= 1/4, the sum has 1/4 <= |xi| <= 9/4. If it has 1/2 <= |xi| <= 2, the sum has
|xi| <= 4, and 0 is possible. The program checks this on random pairs.
"""

import math
import random

from mhb.figlib import FULL, figure

R = random.Random(2)


def vector(a, b):
    r, th = R.uniform(a, b), R.uniform(0, 2 * math.pi)
    return r * math.cos(th), r * math.sin(th)


for _ in range(20000):
    p, q, w = vector(0.5, 2), vector(0, 0.25), vector(0.5, 2)
    assert 0.25 <= math.hypot(p[0] + q[0], p[1] + q[1]) <= 2.25
    assert math.hypot(p[0] + w[0], p[1] + w[1]) <= 4
N = 9
KIND = {(j, k): 0 if k <= j - 3 else 1 if j <= k - 3 else 2 for j in range(N) for k in range(N)}
assert [sum(v == i for v in KIND.values()) for i in range(3)] == [21, 21, 39]

ALT = ("Left: a grid of 9 by 9 cells with a white band along the diagonal, light gray cells below it and dark cells above it. "
       "Right: a large light disc with the center 0, and in it a darker annulus with a small hole at 0.")


def circle(r):
    return [(r * math.cos(math.pi * i / 60), r * math.sin(math.pi * i / 60)) for i in range(120)]


@figure("n13-hbm-paraproduct", size=(FULL * 0.95, 2.5), panels=2, share=False, aspect="equal", ratios=(1, 1), alt=ALT)
def paraproduct(left, right):
    left.axes(0, N, 0, N, xlabel="j", ylabel="k", xticks=[0.5, 4.5, 8.5], xticklabels=["0", "4", "8"], yticks=[0.5, 4.5, 8.5],
              yticklabels=["0", "4", "8"], origin=(0, 0), zero="", over=0.7)
    for (j, k), v in KIND.items():
        cell = [(j + 0.06, k + 0.06), (j + 0.94, k + 0.06), (j + 0.94, k + 0.94), (j + 0.06, k + 0.94)]
        if v < 2:
            left.region(cell, color="ink", k=0.85 if v == 0 else 0.5)
        else:
            left.polygon(cell, color="muted", width=0.4)
    for x, y, tex in ((6.95, 1.95, r"\Pi_b f"), (1.95, 6.95, r"\Pi_f b"), (4.5, 4.5, "R(b, f)")):
        left.label((x, y), tex, pos="center", size="footnotesize", halo=True)
    left.caption = "the pairs $(j, k)$"
    right.view(-4.5, 4.5, -4.5, 4.5)
    right.region(circle(4), color="ink", k=0.93)
    right.region(circle(2.25), color="ink", k=0.72)
    right.region(circle(0.25), color="ink", k=0.93)
    for r in (4, 2.25, 0.25):
        right.polygon(circle(r), color="ink", width=0.6)
    for r, tex in ((4, "4"), (2.25, r"\tfrac94")):
        right.label((r, 0), tex, pos="right", size="scriptsize", gap=3)
    right.label((0.25, 0), r"\tfrac14", pos="right", size="scriptsize", gap=3)
    right.caption = r"frequencies for $j = 0$"
