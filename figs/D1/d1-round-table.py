"""D1, Chapter 2, fig:round-table. The four turns of one seating of A, B, C, D at a round table.

Each table has four seats, numbered 0 to 3 clockwise from the top, and the word under it reads the seats in this
order. The turn by r places moves the person in seat i to seat i + r (mod 4). The method: the program forms the four
turns of the seating ABCD, checks that they are four different words, that each person has the same two neighbours
at all four tables, and that 4! / 4 = 6 classes come out when all 24 seatings are grouped by turns.
"""

import math
from itertools import permutations

from mhb.figlib import FULL, figure, tint

N = 4
BASE = "ABCD"


def turn(w, r):
    out = [""] * len(w)
    for i, ch in enumerate(w):
        out[(i + r) % len(w)] = ch
    return "".join(out)


TURNS = [turn(BASE, r) for r in range(N)]
assert len(set(TURNS)) == N


def neighbours(w, ch):
    i = w.index(ch)
    return {w[(i - 1) % len(w)], w[(i + 1) % len(w)]}


assert all(neighbours(t, ch) == neighbours(BASE, ch) for t in TURNS for ch in BASE)
CLASSES = {min(turn("".join(p), r) for r in range(N)) for p in permutations(BASE)}
assert len(CLASSES) == math.factorial(N) // N == 6

ALT = ("Four round tables in a row, each with four seats at the top, right, bottom and left. The first table has A "
       "at the top, B at the right, C at the bottom and D at the left, and the word ABCD under it. Each next table "
       "is the one before turned by one seat clockwise, with the words DABC, CDAB and BCDA. Arrows join the "
       "tables.")

R = 0.3             # the radius of a table
DX = 1.45           # between two tables


@figure("d1-round-table", size=(FULL, 1.45), alt=ALT)
def tables(c):
    for k, w in enumerate(TURNS):
        cx = k * DX
        c.circle((cx, 0.0), R, color="ink", fill=tint("accent", 0.85))
        for i, ch in enumerate(w):
            a = math.pi / 2 - i * 2 * math.pi / N
            p = (cx + (R + 0.12) * math.cos(a), (R + 0.12) * math.sin(a))
            c.label(p, r"\mathrm{" + ch + "}", pos="center", color="accent" if ch == "A" else "ink",
                    size="footnotesize", gap=0)
            c.label((cx + R * 0.6 * math.cos(a), R * 0.6 * math.sin(a)), str(i), pos="center", color="muted",
                    size="scriptsize")
        c.label((cx, -R - 0.36), r"\mathrm{" + w + "}", pos="center")
        if k < N - 1:
            c.arrow((cx + R + 0.22, 0.0), (cx + DX - R - 0.22, 0.0), color="muted", width=0.8)
