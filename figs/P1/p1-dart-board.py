"""P1, Chapter 1, fig:ps-dart. A point uniform in the unit square: probability is area.

Panel (a): 400 darts from a fixed seed. The disc D has centre (1/2, 1/2) and radius 0.3, so its area is
0.09 pi, about 0.283; the darts in D are in the accent, and the program checks that their share is near the area.
Panel (b): a single point w sits in a square of side e, so its probability is at most e^2 for each e > 0.
"""

import math
import random

from mhb.figlib import FULL, figure, tint

R = 0.3
rng = random.Random(2024)
DARTS = [(rng.random(), rng.random()) for _ in range(400)]
INSIDE = [p for p in DARTS if (p[0] - 0.5) ** 2 + (p[1] - 0.5) ** 2 <= R * R]
AREA = math.pi * R * R
assert abs(len(INSIDE) / len(DARTS) - AREA) < 0.05

ALT = ("Two panels. (a) The unit square with a shaded disc in the middle and 400 random dots; the dots in the disc "
       "are in the accent. (b) The unit square with one point w and a small square of side epsilon around it.")

SQ = [(0, 0), (1, 0), (1, 1), (0, 1)]


@figure("p1-dart-board", size=(FULL, 2.4), panels=2, alt=ALT)
def dart(a, b):
    a.polygon(SQ, color="ink", width=0.8)
    a.circle((0.5, 0.5), R, fill=tint("accent", 0.85), color="accent", width=0.8, layer=1)
    for p in DARTS:
        inside = p in INSIDE
        a.point(p, r=0.9, color="accent" if inside else "muted")
    a.label((0.5 + R * 0.71, 0.5 + R * 0.71), "D", pos="above right", gap=7)
    a.caption = r"$\mathbb{P}(D) = \text{area of } D \approx 0.28$"
    b.polygon(SQ, color="ink", width=0.8)
    w, e = (0.62, 0.38), 0.12
    b.polygon([(w[0] - e / 2, w[1] - e / 2), (w[0] + e / 2, w[1] - e / 2), (w[0] + e / 2, w[1] + e / 2),
               (w[0] - e / 2, w[1] + e / 2)], fill=tint("accent", 0.85), color="accent", width=0.6)
    b.point(w, r=1.8, color="accent")
    b.label((w[0] - e / 2 - 0.02, w[1] + e / 2), r"\omega", pos="above left", gap=2)
    b.brace((w[0] + e / 2, w[1] - e / 2 - 0.02), (w[0] - e / 2, w[1] - e / 2 - 0.02), r"\varepsilon",
            size="footnotesize")
    b.caption = r"$\mathbb{P}(\{\omega\}) \le \varepsilon^2$"
    for c in (a, b):
        c.label((0, 0), "0", pos="below left", size="footnotesize")
        c.label((1, 1), "1", pos="above right", size="footnotesize")
