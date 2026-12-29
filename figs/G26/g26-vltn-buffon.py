"""G26, Chapter 12, fig:vltn-buffon. Buffon's needle with the length l = d.

The lines are y = k d with d = 1. A needle has a centre (x, y) and an angle theta; it meets a line when the
distance of y to the nearest line is at most (l / 2) |sin theta|. The program checks by the midpoint rule that the
probability (1 / pi) times the integral of l |sin theta| / d over [0, pi) is 2 / pi, and draws 40 needles with a
fixed seed, the needles that meet a line in the accent colour. For a clear picture it throws again a needle with an
end closer than 0.06 d to a line.
"""

import math
import random

from mhb.figlib import FULL, figure

D, L = 1.0, 1.0
N = 100000
prob = sum(L * abs(math.sin((k + 0.5) * math.pi / N)) / D for k in range(N)) / N
assert math.isclose(prob, 2 / math.pi, rel_tol=1e-8)

rng = random.Random(7)
NEEDLES = []
while len(NEEDLES) < 40:
    x, y, t = rng.uniform(0.4, 5.6), rng.uniform(0.5, 3.5), rng.uniform(0, math.pi)
    dx, dy = 0.5 * L * math.cos(t), 0.5 * L * math.sin(t)
    lo, hi = min(y - dy, y + dy), max(y - dy, y + dy)
    if min(abs(v - round(v / D) * D) for v in (lo, hi)) < 0.06 * D:
        continue
    hit = math.floor(hi / D) > math.floor(lo / D)
    NEEDLES.append(((x - dx, y - dy), (x + dx, y + dy), hit))
assert len(NEEDLES) == 40

ALT = ("Five horizontal lines at the distance d, and forty short needles of length d thrown at random between them. "
       "The needles that cross a line are drawn in colour and the others in grey.")


@figure("g26-vltn-buffon", size=(FULL * 0.75, 2.2), alt=ALT)
def buffonfig(a):
    a.view(-0.3, 6.6, -0.2, 4.2)
    for k in range(5):
        a.segment((0.0, k * D), (6.0, k * D), color="ink", width=0.6)
    for p, q, hit in NEEDLES:
        a.segment(p, q, color="accent" if hit else "muted", width=1.0 if hit else 0.6)
    a.brace((6.1, 1.0), (6.1, 0.0), label="d", amplitude=3.0)
