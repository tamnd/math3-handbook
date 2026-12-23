"""N16, Chapter 1, fig:mps-skew. An orbit of the skew product F(x, y) = (x + alpha, y + x) with alpha = sqrt 2 - 1.

The program asserts the formula F^n(0, 0) = (n alpha, n (n - 1) alpha / 2) modulo 1, and that the first 1200 points
visit each of the 10 x 10 boxes between 4 and 21 times (the mean is 12).
"""

import math

from mhb.figlib import FULL, figure

ALPHA, N, FEW = math.sqrt(2) - 1, 1200, 12
x = y = 0.0
ORBIT = []
for n in range(N):
    ORBIT.append((x, y))
    for u, v in ((x, n * ALPHA), (y, n * (n - 1) / 2 * ALPHA)):
        assert abs((u - v + 0.5) % 1.0 - 0.5) < 1e-7
    x, y = (x + ALPHA) % 1.0, (y + x) % 1.0
COUNT = {}
for x, y in ORBIT:
    k = (int(10 * x), int(10 * y))
    COUNT[k] = COUNT.get(k, 0) + 1
assert len(COUNT) == 100 and min(COUNT.values()) >= 4 and max(COUNT.values()) <= 21, (min(COUNT.values()), max(COUNT.values()))

ALT = ("Two unit squares. The left one has the first 12 points of the orbit with the numbers 0 to 11. The right one "
       "has 1200 points, which cover the square evenly.")


@figure("n16-mps-skew", size=(FULL * 0.95, 2.5), panels=2, share=True, alt=ALT)
def skew(left, right):
    for c in (left, right):
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
        for t in (0, 1):
            c.label((t, 0), str(t), pos="below", size="scriptsize")
        c.label((0, 1), "1", pos="left", size="scriptsize")
    for n, p in enumerate(ORBIT[:FEW]):
        left.point(p, color="accent", r=1.7)
        left.label(p, str(n), pos="above right" if p[0] < 0.93 else "above left", size="scriptsize", gap=1.5)
    for p in ORBIT:
        right.point(p, color="accent", r=0.55)
