"""G26, Chapter 12, fig:vltn-buffon. Buffon's needle with the length l = d.

The lines are y = k d with d = 1. A needle has a centre (x, y) and an angle theta; it meets a line when the
distance of y to the nearest line is at most (l / 2) |sin theta|. The program checks by the midpoint rule that the
probability (1 / pi) times the integral of l |sin theta| / d over [0, pi) is 2 / pi, and draws 40 needles with a
fixed seed, the needles that meet a line in the accent colour (green) and the others in the muted colour (grey).
The centres have y uniform on an interval of length 3 d, so y modulo d is uniform, and each needle meets a line with
the probability 2 / pi. No needle is thrown again. The seed 351 was chosen for legibility: with it no needle end
lies within 0.045 d of a line, so each hit and each miss is clear in the picture. Here 26 of the 40 needles meet a line.
"""

import math
import random

from mhb.figlib import FULL, figure

D, L = 1.0, 1.0
N = 100000
prob = sum(L * abs(math.sin((k + 0.5) * math.pi / N)) / D for k in range(N)) / N
assert math.isclose(prob, 2 / math.pi, rel_tol=1e-8)

rng = random.Random(351)
NEEDLES = []
for _ in range(40):
    x, y, t = rng.uniform(0.4, 5.6), rng.uniform(0.5, 3.5), rng.uniform(0, math.pi)
    dx, dy = 0.5 * L * math.cos(t), 0.5 * L * math.sin(t)
    lo, hi = min(y - dy, y + dy), max(y - dy, y + dy)
    hit = math.floor(hi / D) > math.floor(lo / D)
    NEEDLES.append(((x - dx, y - dy), (x + dx, y + dy), hit))
assert len(NEEDLES) == 40
assert sum(hit for _, _, hit in NEEDLES) == 26
assert min(abs(e[1] - round(e[1] / D) * D) for p, q, _ in NEEDLES for e in (p, q)) > 0.045 * D

ALT = ("Five horizontal lines at the distance d, and forty needles of length d thrown at random between them. "
       "The 26 needles that cross a line are drawn in green and the other 14 in grey.")


@figure("g26-vltn-buffon", size=(FULL * 0.75, 2.2), alt=ALT)
def buffonfig(a):
    a.view(-0.3, 6.6, -0.2, 4.2)
    for k in range(5):
        a.segment((-0.25, k * D), (6.0, k * D), color="ink", width=0.6)
    for p, q, hit in NEEDLES:
        a.segment(p, q, color="accent" if hit else "muted", width=1.0 if hit else 0.6)
    a.brace((6.1, 1.0), (6.1, 0.0), label="d", amplitude=3.0)
