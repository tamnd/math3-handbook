"""T2, Chapter 5, fig:geon-real-field. The integers of Q(sqrt 2) under both embeddings, a square and two hyperbolas.

The program checks that the square |x| + |y| <= t has the area 2 t^2 = 4 sqrt 8, that its lattice points are 0 and the
points of 1 and -1, and that |xy| <= t^2/4 = sqrt 2 on it, with equality at the four middle points of the sides.
"""

import math

from mhb.figlib import WIDE, figure

R2 = math.sqrt(2)
T = math.sqrt(2 * math.sqrt(8))
assert 2.378 < T < 2.379 and math.isclose(T * T / 4, R2)
PTS = [(a, b, a + b * R2, a - b * R2) for a in range(-9, 10) for b in range(-9, 10)]
assert sorted((a, b) for a, b, x, y in PTS if abs(x) + abs(y) <= T) == [(-1, 0), (0, 0), (1, 0)]
for k in range(101):
    x = T * k / 100
    assert x * (T - x) <= R2 + 1e-12
M = 4.0
ALT = ("A slanted pattern of dots in the plane with the axes x and y. A shaded square stands on its corner at the center. "
       "It contains the dots (1, 1), (0, 0) and (-1, -1). Four branches of hyperbolas touch the middle points of its sides.")


@figure("t2-geon-real-field", size=(WIDE * 0.94, 3.4), alt=ALT)
def plot(c):
    c.region([(T, 0), (0, T), (-T, 0), (0, -T)], color="accent")
    c.axes(-M, M, -M, M, xlabel="x", ylabel="y", xticks=(), yticks=(), over=0.4, zero="")
    c.path([(T, 0), (0, T), (-T, 0), (0, -T)], closed=True, color="accent", width=1.0)
    arc = [(R2 / M * (M * M / R2) ** (k / 60), M * (R2 / M / M) ** (k / 60)) for k in range(61)]
    assert all(math.isclose(x * y, R2) for x, y in arc)
    for sx in (1, -1):
        for sy in (1, -1):
            c.path([(sx * x, sy * y) for x, y in arc], color="muted", width=0.8)
    for a, b, x, y in PTS:
        if max(abs(x), abs(y)) <= M:
            c.point((x, y), color="ink", r=1.8)
    c.label((1, 1), "1", pos="below left", size="footnotesize")
    c.label((R2, -R2), r"\sqrt2", pos="below right", size="footnotesize")
    c.label((T, 0), "t", pos="below right", size="footnotesize")
    c.label((3.3, R2 / 3.3), r"xy = \sqrt2", pos="right", size="footnotesize", gap=22)
