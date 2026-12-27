"""F8 Chapter 4, fig:qelm-cooper. The test points for ((2 < x and x < 6) or 9 < x) and 4 | x.

The program computes the test points t + r for t in B = {2, 9} and r = 1, ..., 4, and the ones that are solutions. It
checks that x is a solution if and only if it is a multiple of 4 in one of the two segments.
"""

from mhb.figlib import FULL, figure

DELTA, LOWER = 4, (2, 9)


def phi(x):
    return ((2 < x < 6) or 9 < x) and x % 4 == 0


TESTS = {t: [t + r for r in range(1, DELTA + 1)] for t in LOWER}
assert TESTS == {2: [3, 4, 5, 6], 9: [10, 11, 12, 13]}
FOUND = [x for t in LOWER for x in TESTS[t] if phi(x)]
assert FOUND == [4, 12] and [x for x in range(-50, 20) if phi(x)] == [4, 12, 16]

ALT = ("A number line from 0 to 17 with long marks at the multiples of 4. Thick segments go from 2 to 6 and from 9 "
       "to the right without end. Above the line, the test points 3, 4, 5, 6 follow the bound 2, and the test points "
       "10, 11, 12, 13 follow the bound 9. The points 4 and 12 are full, the other test points are empty circles.")


@figure("f8-qelm-cooper", size=(FULL * 0.95, 1.5), alt=ALT)
def cooper(c):
    s, up = 0.55, 0.62
    c.arrow((-0.5 * s, 0), (18.2 * s, 0), color="muted", width=0.5)
    c.label((18.2 * s, 0), "x", pos="right", size="small", gap=3)
    c.segment((2 * s, 0), (6 * s, 0), color="accent", width=2.2)
    c.segment((9 * s, 0), (17.6 * s, 0), color="accent", width=2.2)
    for x in range(0, 18):
        h = 0.16 if x % 4 == 0 else 0.07
        c.segment((x * s, -h), (x * s, h), color="ink", width=1.0 if x % 4 == 0 else 0.5)
        if x % 4 == 0 or x in LOWER or x == 6:
            c.label((x * s, -0.1), str(x), pos="below", size="small", gap=4)
    for v in (2, 6, 9):
        c.point((v * s, 0), r=2.2, hollow=True, color="accent")
    for t in LOWER:
        c.label((t * s, up), f"{t} + r", pos="center", size="small")
        for x in TESTS[t]:
            ok = phi(x)
            c.point((x * s, up), r=2.6 if ok else 2.0, hollow=not ok, color="accent" if ok else "ink")
        c.label((TESTS[t][0] * s, up), "r = 1", pos="above", size="scriptsize", gap=5)
        c.label((TESTS[t][-1] * s, up), "4", pos="above", size="scriptsize", gap=5)
    for x in FOUND:
        c.segment((x * s, up - 0.12), (x * s, 0.2), color="accent", width=0.6, dash="dashed")
