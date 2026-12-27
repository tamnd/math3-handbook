"""F8 Chapter 4, fig:qelm-divisibility. The multiples of 6 strictly between 3a and 2b, for four pairs (a, b).

The program solves a < 2x, 3x < b by a search in the integers and checks that the solutions are the x with 6x strictly
between 3a and 2b.
"""

from mhb.figlib import FULL, figure

ROWS = [(0, 1), (0, 4), (1, 9), (2, 3)]
FOUND = []
for a, b in ROWS:
    sol = [x for x in range(-50, 51) if a < 2 * x and 3 * x < b]
    assert [6 * x for x in sol] == [m for m in range(-300, 301) if m % 6 == 0 and 3 * a < m < 2 * b]
    FOUND.append(sol)
assert FOUND == [[], [1], [1, 2], []] and 3 * ROWS[3][0] == 2 * ROWS[3][1] == 6

ALT = ("Four number lines from 0 to 18 with marks at 0, 6, 12 and 18. For a = 0 and b = 1 the open interval from 0 "
       "to 2 contains no mark. For a = 0 and b = 4 the interval from 0 to 8 contains 6. For a = 1 and b = 9 the "
       "interval from 3 to 18 contains 6 and 12. For a = 2 and b = 3 both ends are 6 and there is no interval.")


@figure("f8-qelm-divisibility", size=(FULL * 0.95, 2.2), alt=ALT)
def divisibility(c):
    s, gap = 0.42, 0.85
    for i, ((a, b), sol) in enumerate(zip(ROWS, FOUND)):
        y = -gap * i
        c.arrow((-1.2 * s, y), (20.3 * s, y), color="muted", width=0.5)
        c.label((-2.0 * s, y), f"a = {a}, \\; b = {b}", pos="left", size="small", gap=2)
        lo, hi = 3 * a, 2 * b
        if lo < hi:
            c.segment((lo * s, y), (hi * s, y), color="accent", width=2.4)
        for m in range(0, 19, 6):
            c.segment((m * s, y - 0.13), (m * s, y + 0.13), color="ink", width=1.0)
            c.label((m * s, y), str(m), pos="below", size="scriptsize", gap=6)
        for v in {lo, hi}:
            c.point((v * s, y), r=2.2, hollow=True, color="accent")
        for x in sol:
            c.point((6 * x * s, y), r=2.6, color="accent")
            c.label((6 * x * s, y), f"x = {x}", pos="above", size="scriptsize", gap=5, color="accent")
        if not sol:
            c.text((20.3 * s, y), "none", pos="right", size="small", gap=5, color="muted")
        else:
            c.label((20.3 * s, y), "6x", pos="right", size="small", gap=5, color="muted")
