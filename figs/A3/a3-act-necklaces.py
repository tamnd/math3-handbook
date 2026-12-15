"""A3, Chapter 4, fig:act-necklaces. The necklaces of six beads in two colours.

The group Z/6 of the turns of a ring acts on the 2^6 = 64 strings of six beads, each bead white or dark. The program
finds the orbits by brute force, 14 of them, and checks Burnside's count: the turn by i steps fixes 2^gcd(i, 6)
strings, and (64 + 2 + 4 + 8 + 4 + 2) / 6 = 14. It draws one ring for each orbit, the string that is least as a
binary number, and writes the size of the orbit under it.
"""

import math

from mhb.figlib import FULL, figure, tint

N = 6
ALL = [tuple((m >> i) & 1 for i in range(N)) for m in range(2 ** N)]


def turn(c, i):
    return tuple(c[(k - i) % N] for k in range(N))


ORBITS = {}
for c in ALL:
    key = min(turn(c, i) for i in range(N))
    ORBITS.setdefault(key, set()).add(c)
assert len(ORBITS) == 14
FIX = [sum(1 for c in ALL if turn(c, i) == c) for i in range(N)]
assert FIX == [2 ** math.gcd(i, N) for i in range(N)] == [64, 2, 4, 8, 4, 2]
assert sum(FIX) // N == 14
REPS = sorted(ORBITS, key=lambda c: (sum(c), [-x for x in c]))
assert sorted(len(ORBITS[r]) for r in REPS) == [1, 1, 2, 3, 3] + [6] * 9

ALT = ("Fourteen rings of six beads, in two rows of seven, each bead white or shaded, with a number under each ring: "
       "how many of the 64 strings of beads give that ring when it is turned. Two numbers are 1, one is 2, two are "
       "3 and nine are 6, and they add up to 64.")


@figure("a3-act-necklaces", size=(FULL, 1.9), alt=ALT)
def necklaces(c):
    total = 0
    for k, rep in enumerate(REPS):
        row, col = divmod(k, 7)
        cx, cy = 1.15 * col, -1.45 * row
        c.circle((cx, cy), 0.38, color="muted", width=0.5)
        for i in range(N):
            a = math.pi / 2 - 2 * math.pi * i / N
            p = (cx + 0.38 * math.cos(a), cy + 0.38 * math.sin(a))
            c.circle(p, 0.1, color="ink", width=0.6, fill=tint("accent", 0.3) if rep[i] else "white")
        c.text((cx, cy - 0.55), str(len(ORBITS[rep])), pos="below", size="scriptsize")
        total += len(ORBITS[rep])
    assert total == 64
