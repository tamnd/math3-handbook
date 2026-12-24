"""D7, Chapter 11, fig:glim-sidorenko. The density of the 4-cycle against the edge density for random step functions.

Each step function has 2 to 5 blocks with random lengths and random values; a power of the values moves the edge density
over the whole interval. The program checks that no point is below the curve p^4.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from glimkit import Rand  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

R = Rand(11)
CLOUD = []
for s in range(400):
    k = 2 + s % 4
    size = [R.float() + 0.05 for _ in range(k)]
    size = [x / sum(size) for x in size]
    power = 8 ** (2 * R.float() - 1)
    w = [[0.0] * k for _ in range(k)]
    for i in range(k):
        for j in range(i + 1):
            w[i][j] = w[j][i] = R.float() ** power
    p = sum(size[i] * size[j] * w[i][j] for i in range(k) for j in range(k))
    c4 = sum(size[i] * size[j] * sum(size[z] * w[i][z] * w[j][z] for z in range(k)) ** 2
             for i in range(k) for j in range(k))
    CLOUD.append((p, c4))
assert all(c >= p ** 4 for p, c in CLOUD) and len(CLOUD) == 400
SPECIAL = [((1 / 4, 1 / 81), "xy", "above left"), ((1 / 2, 1 / 8), "K_2", "above left")]
assert all(c > p ** 4 for (p, c), _, _ in SPECIAL)

ALT = ("A square with the edge density to the right and the density of the 4-cycle upward. A curve rises slowly at "
       "first and then steeply to the upper right corner. Many small gray dots lie above it, most of them near the "
       "curve. Two black dots, for the functions xy and K2, are above the curve.")


@figure("d7-glim-sidorenko", size=(0.7 * FULL, 2.9), alt=ALT)
def draw(c):
    c.axes(0, 1, 0, 1, xlabel="p", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[0.25, 0.5, 0.75, 1], over=0.05)
    c.scatter(CLOUD, color="muted", r=0.9)
    c.function(lambda t: t ** 4, 0, 1, color="ink", width=style.CURVE)
    c.label((0.9, 0.9 ** 4), "p^4", pos="right", gap=5)
    for p, name, pos in SPECIAL:
        c.point(p, name, pos=pos, r=2.2, halo=True)
