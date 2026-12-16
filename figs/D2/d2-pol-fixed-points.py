"""D2, Chapter 10, fig:pol-fixed-points. The 6 turns of the places of a necklace with 6 beads and their cycles.

The method: for r = 0, ..., 5 the program splits the places 0, ..., 5 into the cycles of i -> i + r mod 6. It checks
that there are gcd(r, 6) cycles, that the turn fixes 2^gcd(r, 6) binary words (counted by brute force over the 64
words), and that the mean of the fixed counts is 84/6 = 14. Each cycle gets its own colour.
"""

import math
from itertools import product

from mhb.figlib import FULL, figure, style

N = 6


def cycles(r):
    seen, out = set(), []
    for i in range(N):
        if i not in seen:
            cyc, j = [], i
            while j not in seen:
                seen.add(j)
                cyc.append(j)
                j = (j + r) % N
            out.append(cyc)
    return out


WORDS = list(product((0, 1), repeat=N))
FIX = [sum(1 for w in WORDS if all(w[(i + r) % N] == w[i] for i in range(N))) for r in range(N)]
assert [len(cycles(r)) for r in range(N)] == [math.gcd(r, N) for r in range(N)]
assert FIX == [2 ** math.gcd(r, N) for r in range(N)] == [64, 2, 4, 8, 4, 2]
assert sum(FIX) == 84 and sum(FIX) // N == 14
COLS = ["series1", "series2", "series3", "series4", "series5", "muted"]

ALT = ("Six hexagons of six points, for the turns rho to the power 0 to 5. In each hexagon arrows join point i to "
       "point i + r, and each cycle has its own colour: six single points for r = 0, one cycle of 6 for r = 1 and "
       "5, two triangles for r = 2 and 4, three diameters for r = 3. Under the hexagons: 6, 1, 2, 3, 2, 1 cycles "
       "and 64, 2, 4, 8, 4, 2 fixed words.")


def pos(x, i):
    a = math.radians(90 - 60 * i)
    return (x + 0.5 * math.cos(a), 0.5 * math.sin(a))


def shrink(p, q, t=0.16):
    return ((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), (q[0] - t * (q[0] - p[0]), q[1] - t * (q[1] - p[1])))


@figure("d2-pol-fixed-points", size=(FULL, 1.75), alt=ALT)
def fixed(c):
    for r in range(N):
        x = 1.45 * r
        cyc = cycles(r)
        for k, cy in enumerate(cyc):
            col = COLS[k]
            if r == 3:
                a, b = shrink(pos(x, cy[0]), pos(x, cy[1]), 0.12)
                c.arrow(a, b, color=col, width=style.VECTOR, both=True)
            elif r:
                for i in cy:
                    a, b = shrink(pos(x, i), pos(x, (i + r) % N))
                    c.arrow(a, b, color=col, width=style.VECTOR)
            for i in cy:
                c.point(pos(x, i), color=col, r=2.0)
        for i in range(N):
            a = math.radians(90 - 60 * i)
            c.label((x + 0.68 * math.cos(a), 0.68 * math.sin(a)), str(i), pos="center", size="tiny", color="muted")
        c.label((x, 0.98), rf"\rho^{r}", pos="center", size="footnotesize")
        g = math.gcd(r, N)
        c.text((x, -0.95), f"{g} cycle" + ("s" if g > 1 else ""), size="scriptsize")
        c.text((x, -1.22), f"{FIX[r]} fixed", size="scriptsize")
