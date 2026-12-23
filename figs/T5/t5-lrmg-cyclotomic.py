"""T5, Chapter 7, fig:lrmg-cyclotomic. The units modulo 27 with the subgroups G(1) and G(2).

The program computes the sets and the ranges of the lower and the upper numbers from i(sigma_a) = gcd(a - 1, 27).
"""

import math

from mhb.figlib import FULL, figure, tint

UNITS = [a for a in range(27) if a % 3]
SETS = [[a for a in UNITS if (a - 1) % 3 ** m == 0] for m in range(4)]
assert [len(s) for s in SETS] == [18, 9, 3, 1] and SETS[2] == [1, 10, 19]
for u in range(9):
    G = [a for a in UNITS if a == 1 or math.gcd(a - 1, 27) >= u + 1]
    m = 0 if u == 0 else 1 if u <= 2 else 2
    assert G == SETS[m]
assert [sum(len(SETS[1 if u <= 2 else 2]) for u in range(1, t + 1)) / 18 for t in (0, 2, 8)] == [0, 1, 2]

ALT = ("Three nested frames. The outer one is the group modulo 27. Its part outside the second frame has the nine "
       "elements 2, 5, 8, 11, 14, 17, 20, 23, 26, with the labels u = 0 and v = 0. The second frame G(1) has also "
       "4, 7, 13, 16, 22, 25, with the ranges 0 < u <= 2 and 0 < v <= 1. The inner frame G(2) has 1, 10, 19, with "
       "the ranges 2 < u <= 8 and 1 < v <= 2.")
PARTS = [([a for a in SETS[0] if a not in SETS[1]], 3, 0.0, 4.4, "G(0)", "u = 0", "v = 0"),
         ([a for a in SETS[1] if a not in SETS[2]], 2, 4.6, 8.8, "G(1)", r"0 < u \leq 2", r"0 < v \leq 1"),
         (SETS[2], 1, 9.0, 12.4, "G(2)", r"2 < u \leq 8", r"1 < v \leq 2")]


@figure("t5-lrmg-cyclotomic", size=(FULL, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.35, 13.3, -3.6, 3.6)
    for m, (_, _, x0, _, _, _, _) in enumerate(PARTS):
        c.rounded_rect(x0 - 0.1, -3.3 + 0.3 * m, 13.0 - 0.3 * m, 3.3 - 0.3 * m, 0.15, color="accent", width=0.9,
                       fill=tint("accent", 0.9 - 0.13 * m))
    for part, columns, x0, x1, name, low, up in PARTS:
        middle = (x0 + x1) / 2
        c.label((middle, 2.2), name, pos="center", size="small", gap=0)
        for i, a in enumerate(part):
            x = middle + 1.25 * (i % columns - (columns - 1) / 2)
            c.label((x, 1.15 - 0.85 * (i // columns)), str(a), pos="center", size="footnotesize", gap=0)
        c.label((middle, -1.55), low, pos="center", size="footnotesize", gap=0)
        c.label((middle, -2.2), up, pos="center", size="footnotesize", gap=0)
