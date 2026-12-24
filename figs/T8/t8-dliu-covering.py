"""T8, Chapter 3, fig:dliu-covering. The intervals with the radius q^(-n) around the fractions p/q for n = 3 and n = 4.

The program merges the intervals inside [0, 1] and checks the lengths 0.792 and 0.338 of the unions.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

LAST = 8


def intervals(n, q):
    r = Fraction(1, q**n)
    return [(max(Fraction(0), Fraction(p, q) - r), min(Fraction(1), Fraction(p, q) + r)) for p in range(q + 1)]


def union(n):
    out = []
    for lo, hi in sorted(i for q in range(2, LAST + 1) for i in intervals(n, q)):
        if out and lo <= out[-1][1]:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return out


for n, want in ((3, 0.792), (4, 0.338)):
    assert abs(float(sum(hi - lo for lo, hi in union(n))) - want) < 0.0006

ALT = ("Two panels for n = 3 and n = 4. Each panel has one row for each q from 2 to 8, with short intervals around the fractions "
       "p/q in [0, 1], and a last row with the union of all of them. For n = 3 the union covers most of [0, 1]. For n = 4 the "
       "intervals are much shorter and large gaps remain.")


@figure("t8-dliu-covering", size=(FULL, 1.9), panels=2, aspect="auto", alt=ALT)
def plot(a, b):
    for c, n in ((a, 3), (b, 4)):
        c.view(-0.16, 1.04, -3.6, 8.2)
        for q in range(2, LAST + 1):
            y = 9 - q
            c.segment((0, y), (1, y), color="light", width=0.4)
            c.label((-0.03, y), f"q={q}" if q == 2 else str(q), pos="left", size="scriptsize")
            for lo, hi in intervals(n, q):
                c.segment((float(lo), y), (float(hi), y), color="ink", width=1.8)
        c.segment((0, -0.4), (1, -0.4), color="light", width=0.4)
        for lo, hi in union(n):
            c.segment((float(lo), -0.4), (float(hi), -0.4), color="series1", width=3.2)
        for x in (0, 1):
            c.label((x, -0.9), str(x), pos="below", size="scriptsize")
        c.label((0.5, -1.2), f"n={n}", pos="below", size="small")
