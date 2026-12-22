"""T2, Chapter 10, fig:dzet-l-values. The partial sums of the series of chi_d(m)/m for d = -4, -23 and 5.

The program computes the characters from the Kronecker symbol and checks the three limits pi/4, 3 pi/sqrt 23 and
2 log e/sqrt 5 with the partial sums over 20000 full periods.
"""

import math

from mhb.figlib import FULL, figure


def symbol(d, p):                                      # the Kronecker symbol for a prime p
    if p == 2:
        return 0 if d % 2 == 0 else (1 if d % 8 == 1 else -1)
    r = pow(d % p, (p - 1) // 2, p)
    return -1 if r == p - 1 else r


def chi(d, m):
    out, p = 1, 2
    while m > 1:
        while m % p == 0:
            out, m = out * symbol(d, p), m // p
        p += 1
    return out


EPS = (1 + math.sqrt(5)) / 2
LIMITS = {-4: math.pi / 4, -23: 3 * math.pi / math.sqrt(23), 5: 2 * math.log(EPS) / math.sqrt(5)}
PERIOD = {d: [chi(d, m) for m in range(1, abs(d) + 1)] for d in LIMITS}
SUMS, TOP = {}, 100
for d, v in PERIOD.items():
    total, row = 0.0, []
    assert sum(v) == 0 and all(chi(d, m + abs(d)) == v[m - 1] for m in range(1, abs(d) + 1))
    for m in range(1, 20000 * abs(d) + 1):
        total += v[(m - 1) % abs(d)] / m
        if m <= TOP:
            row.append(total)
    SUMS[d] = row
    assert abs(total - LIMITS[d]) < 1e-3

ALT = ("Three step curves over m from 1 to 100. Each begins at 1 and comes close to its dashed line. The line for d = -23 "
       "has the height 1.965, the line for d = -4 the height 0.785, and the line for d = 5 the height 0.430.")


@figure("t2-dzet-l-values", size=(4.8, 2.7), alt=ALT, aspect="auto")
def plot(c):
    u = 40                                               # units of the y axis for the value 1
    c.axes(0, TOP, 0, 2.5 * u, xlabel="m", ylabel="", xticks=(20, 40, 60, 80, 100), yticks=(0.5 * u, u, 1.5 * u, 2 * u),
           yticklabels=("0.5", "1", "1.5", "2"), over=2)
    for d, color, name in ((-23, "series1", "d = -23"), (-4, "series2", "d = -4"), (5, "series3", "d = 5")):
        c.segment((0, u * LIMITS[d]), (TOP, u * LIMITS[d]), color=color, width=0.7, dash="dashed")
        pts = []
        for m, v in enumerate(SUMS[d], start=1):
            pts += [(m, u * v), (min(m + 1, TOP), u * v)]
        c.polyline(pts, color=color, width=0.9)
        c.label((TOP, u * LIMITS[d]), name, pos="right", color=color, size="footnotesize")
