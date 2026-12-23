"""N16, Chapter 4, fig:wmx-correlations. The measure of A and T^-n A against n for three systems.

Left: the rotation by sqrt 2 - 1 and A = [0, 1/2), with the formula 1/2 - ||n alpha||, which is checked against the
overlap of two half circles. Middle: the Markov shift with the rows (0.9, 0.1), (0.5, 0.5) and A = [0], with exact
powers and the formula 25/36 + 5/36 0.4^n. Right: Chacon's map and A = [0, 2/3), exact from the words of the towers.
The program asserts the values 1/2 - 1/(2 3^(k+1)) at the heights, and that the largest value from n = 1 on is at n = 81.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

ALPHA, NL, NM, NR = math.sqrt(2) - 1, 40, 12, 90


def overlap(n, cells=4000):
    return sum((((i + 0.5) / cells + n * ALPHA) % 1.0) < 0.5 for i in range(cells // 2)) / cells


ROT = []
for n in range(NL + 1):
    t = (n * ALPHA) % 1.0
    ROT.append(0.5 - min(t, 1 - t))
    assert abs(overlap(n) - ROT[-1]) < 1e-3

P, Q = ((Fr(9, 10), Fr(1, 10)), (Fr(1, 2), Fr(1, 2))), ((Fr(1), Fr(0)), (Fr(0), Fr(1)))
MARKOV = []
for n in range(NM + 1):
    MARKOV.append(Fr(5, 6) * Q[0][0])
    assert MARKOV[-1] == Fr(25, 36) + Fr(5, 36) * Fr(2, 5) ** n
    Q = tuple(tuple(sum(Q[i][k] * P[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))

WORDS = ["0"]
while len(WORDS[-1]) < 1000:
    WORDS.append(WORDS[-1] * 2 + "1" + WORDS[-1])


def chacon(n):
    k = next(k for k, w in enumerate(WORDS) if len(w) >= max(n, 1))
    w, h, p = WORDS[k], len(WORDS[k]), 0
    for i in range(h):
        j = i + n
        if w[i] == "0":
            p += 2 * (w[j] == "0") if j < h else (w[j - h] == "0") + (j > h and w[j - h - 1] == "0")
    return Fr(p, 3 ** (k + 1))


CHACON = [Fr(2, 3)] + [chacon(n) for n in range(1, NR + 1)]
for k, h in enumerate((1, 4, 13, 40)):
    assert CHACON[h] == Fr(1, 2) - Fr(1, 2 * 3 ** (k + 1))
assert CHACON[81] == max(CHACON[1:])

ALT = ("Three graphs over the number of steps, each with the heights 0 to 0.88. Left, the points go up and down between "
       "0 and one half and never settle. Middle, the points fall fast to a dashed line at 0.69. Right, most points "
       "are close to a dashed line at 0.44, and some stay away from it.")


@figure("n16-wmx-correlations", size=(FULL * 0.95, 2.35), panels=3, share=False, aspect="auto", alt=ALT)
def correlations(left, middle, right):
    for c, vals, top, ticks, sq, name in (
            (left, ROT, NL, [20, 40], 0.25, "rotation"),
            (middle, MARKOV, NM, [5, 10], 25 / 36, "Markov shift"),
            (right, CHACON, NR, [27, 81], 4 / 9, "Chacon's map")):
        c.axes(0, top * 1.06, 0, 0.88, xlabel="n", ylabel="", xticks=ticks, yticks=[0.25, 0.5, 0.75],
               yticklabels=["0.25", "0.5", "0.75"], over=0.0)
        pts = [(n, float(v)) for n, v in enumerate(vals)]
        c.polyline(pts, color="light", width=0.6)
        for p in pts:
            c.point(p, color="accent", r=1.2 if c is right else 1.5)
        c.segment((0, sq), (top * 1.04, sq), color="ink", width=0.8, dash="dashed")
        c.text((top * 0.53, 0.88), name, pos="above", size="footnotesize")
