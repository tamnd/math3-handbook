"""D1, Chapter 16, fig:binary-search. Binary search for x = 37 in a sorted list of 16 numbers.

Each row is one round. The cells from lo to hi - 1, the interval left to search, are shaded, and a ring marks the
middle element. On the right each row says what the comparison found. The method: the program runs the algorithm of
the text, records lo, hi and mid in each round, and checks that it compares x with 29, 50, 41 and 37 and finds x at
position 9 in the fourth round, and that each interval is at most half as long as the one before.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d1 import cell  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

A = [3, 7, 10, 14, 18, 21, 24, 27, 29, 37, 41, 46, 50, 55, 61, 68]
X = 37
assert A == sorted(A)


def search(a, x):
    lo, hi, rounds = 0, len(a), []
    while lo < hi:
        mid = lo + (hi - lo) // 2
        rounds.append((lo, hi, mid))
        if a[mid] == x:
            return mid, rounds
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return None, rounds


POS, ROUNDS = search(A, X)
assert POS == 9 and [A[m] for _, _, m in ROUNDS] == [29, 50, 41, 37]
assert all(h2 - l2 <= (h1 - l1) // 2 for (l1, h1, _), (l2, h2, _) in zip(ROUNDS, ROUNDS[1:]))

ALT = ("Four rows of the same sixteen numbers 3, 7, 10, 14, 18, 21, 24, 27, 29, 37, 41, 46, 50, 55, 61, 68. In row 1 "
       "all cells are shaded and 29 is ringed; the note says 29 < 37. In row 2 the cells from 37 to 68 are shaded "
       "and 50 is ringed, with 50 > 37. In row 3 the cells 37, 41, 46 are shaded and 41 is ringed, with 41 > 37. In "
       "row 4 only 37 is shaded and ringed, with 37 = 37, found.")

S = 0.34       # the side of a cell
DY = 0.5       # from one row to the next


@figure("d1-binary-search", size=(FULL, 1.75), alt=ALT)
def binary_search(c):
    for r, (lo, hi, mid) in enumerate(ROUNDS):
        y = -r * DY
        for i, v in enumerate(A):
            cell(c, i * S, y, S, lo <= i < hi, k=0.8, text=str(v), size="footnotesize")
        c.circle((mid * S + S / 2, y + S / 2), S * 0.44, color="accent", width=style.CURVE)
        c.text((-0.12, y + S / 2), f"round {r + 1}", pos="left", size="footnotesize")
        v = A[mid]
        rel = "<" if v < X else (">" if v > X else "=")
        note = f"{v} {rel} {X}" + (r",\ \text{found}" if v == X else "")
        c.label((len(A) * S + 0.12, y + S / 2), note, pos="right", size="footnotesize")
    for i in range(len(A)):
        c.label((i * S + S / 2, S + 0.02), str(i), pos="above", size="scriptsize", color="muted", gap=1.0)
