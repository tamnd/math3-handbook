"""T2, Chapter 7, fig:unth-opening. The positive units of Z[sqrt 2] in the plane and on the line of logarithms.

The program checks that the powers of 1 + sqrt 2 have norm 1 or -1, that no other positive unit lies in the window, and
that the logarithms are the multiples of log(1 + sqrt 2) = 0.881...
"""

import math

from mhb.figlib import WIDE, figure

R2 = math.sqrt(2)
E = {k: None for k in range(-3, 4)}
a, b = 1, 0
for k in range(4):
    E[k] = (a, b)
    n = a * a - 2 * b * b
    assert n == (-1) ** k
    E[-k] = (a * n, -b * n)
    a, b = a + 2 * b, a + b
PTS = {k: (a + b * R2, a - b * R2) for k, (a, b) in E.items()}
L = math.log(1 + R2)
assert int(1000 * L) == 881
for k, (u, v) in PTS.items():
    assert math.isclose(math.log(u), k * L, abs_tol=1e-9) and math.isclose(u * v, (-1) ** k)
M = 15.0  # the picture shows 0 < u < M and LOW < u' < TOP
LOW, TOP = -15.0, 7.0
found = {(a, b) for a in range(-12, 13) for b in range(-12, 13)
         if abs(a * a - 2 * b * b) == 1 and 0 < a + b * R2 < M and abs(a - b * R2) < M}
assert found == set(E.values())
ALT = ("Above, the right half of a plane with one branch of each of the hyperbolas xy = 1 and xy = -1. Seven points "
       "lie on them, some near the horizontal axis and some near the vertical one. Below, a line with seven evenly "
       "spaced points, labelled by the exponents from -3 to 3.")


@figure("t2-unth-opening", size=(WIDE * 0.94, 3.6), alt=ALT)
def plot(c):
    c.axes(-1, M, LOW, TOP, xlabel="", ylabel="u'", xticks=(), yticks=(), over=0.4, zero="")
    for s, end in ((1, TOP), (-1, -LOW)):
        c.path([(M ** t * end ** (t - 1), s * M ** -t * end ** (1 - t)) for t in (k / 80 for k in range(81))],
               color="muted", width=0.8)
    for u, v in PTS.values():
        c.point((u, v), color="accent", r=2.0)
    c.label((M + 0.4, 0), "u", pos="right", size="small", gap=2)
    c.label((3.1, PTS[1][1]), r"1 + \sqrt2", pos="below right", size="footnotesize", gap=4)
    c.label(PTS[2], r"3 + 2\sqrt2", pos="above", size="footnotesize", gap=5)
    c.label(PTS[3], r"7 + 5\sqrt2", pos="below", size="footnotesize", gap=5)
    c.label(PTS[0], "1", pos="above right", size="footnotesize", gap=4)
    c.label(PTS[-1], r"\sqrt2 - 1", pos="below right", size="footnotesize", gap=5)
    c.label(PTS[-2], r"3 - 2\sqrt2", pos="right", size="footnotesize", gap=6)
    c.label(PTS[-3], r"5\sqrt2 - 7", pos="right", size="footnotesize", gap=6)
    x0, h, y = 7.0, 2.4, -17.6
    c.segment((x0 - 3.4 * h, y), (x0 + 3.4 * h, y), color="ink", width=0.5)
    for k in range(-3, 4):
        c.point((x0 + k * h, y), color="accent", r=2.0)
        c.label((x0 + k * h, y), str(k) if k else "0", pos="below", size="footnotesize", gap=5)
    c.label((x0 + 3.4 * h, y), r"\log u", pos="above", size="footnotesize", gap=4)
    c.text((x0 - 2.9 * h, y), r"multiples of 0.881...", pos="above", size="footnotesize", gap=5)
