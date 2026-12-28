"""G14, Chapter 4, fig:sfin-induction. The numbers h^i(I(m)) for the ideal sheaf I of a smooth rational curve of degree 6.

The curve has the exponents 0, 1, 5, 6. The program counts sums of exponents and checks the Euler characteristic.
"""

from itertools import combinations_with_replacement
from math import comb

from mhb.figlib import FULL, figure

A, D, LOW, HIGH = (0, 1, 5, 6), 6, -6, 6


def h(i, m):
    rank = len({sum(c) for c in combinations_with_replacement(A, m)}) if m >= 0 else 0
    if i == 0:
        return (comb(m + 3, 3) if m >= 0 else 0) - rank
    if i == 1:
        return max(D * m + 1, 0) - rank
    if i == 2:
        return max(-D * m - 1, 0)
    return comb(-m - 1, 3) if i == 3 and m <= -4 else 0


START = {1: 4, 2: 0, 3: -3, 4: LOW}     # from here on the row i has only zeros
for i, s in START.items():
    assert all(h(i, m) == 0 for m in range(s, 12)) and (i == 4 or h(i, s - 1) > 0)
for m in range(LOW, 12):
    assert sum((-1) ** i * h(i, m) for i in range(4)) == (m + 3) * (m + 2) * (m + 1) // 6 - (D * m + 1)
assert [h(1, m) for m in range(5)] == [0, 3, 4, 3, 0]

ALT = ("A table with the rows i = 0 to 4 and the columns m = -6 to 6. Row 0 has 1, 4, 10, 25, 47 for m = 2 to 6. Row 1 "
       "has 3, 4, 3 for m = 1 to 3. Row 2 has 35, 29, 23, 17, 11, 5 for m = -6 to -1. Row 3 has 10, 4, 1 for m = -6 to "
       "-4. A tinted region of zeros begins at m = 4 in row 1, at 0 in row 2, at -3 in row 3 and fills row 4.")


@figure("g14-sfin-induction", size=(FULL, 2.35), alt=ALT)
def table(c):
    w, t = 1.0, 0.72
    for i in range(5):
        y = i * t
        c.label((LOW - 1.0, y), f"i = {i}", pos="left", size="small")
        if i:
            s = START[i]
            c.region([(s - 0.5, y - t / 2), (HIGH + 0.5, y - t / 2), (HIGH + 0.5, y + t / 2), (s - 0.5, y + t / 2)],
                     color="series1", k=0.86)
        for m in range(LOW, HIGH + 1):
            v = h(i, m)
            if v:
                c.label((m * w, y), str(v), pos="center", size="small")
            else:
                c.point((m * w, y), color="muted", r=0.8)
    steps = [(LOW - 0.5, 3.5 * t)]
    for i in (3, 2, 1):
        steps += [(START[i] - 0.5, (i + 0.5) * t), (START[i] - 0.5, (i - 0.5) * t)]
    steps.append((HIGH + 0.5, 0.5 * t))
    c.polyline(steps, color="series1", width=1.3)
    for m in range(LOW, HIGH + 1):
        c.label((m * w, -t / 2 - 0.08), str(m), pos="below", size="footnotesize", color="muted")
    c.label((LOW - 1.0, -t / 2 - 0.08), "m", pos="below left", size="small", color="muted")
