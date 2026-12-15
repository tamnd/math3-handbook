"""D1, Chapter 16, fig:insertion-sort-trace. Insertion sort on the list 5, 2, 4, 6, 1, 3.

Each row shows the list before the pass for i = 1, ..., 5, and the last row the result. The sorted part a_0, ..., a_{i-1}
is shaded, the element x = a_i is ringed, and an arrow under the row takes x to its place j. On the right are the
comparisons and the shifts of the pass. The method: the program runs insertion sort as in the text, records each row,
the place j and the counts, and checks the totals 12 comparisons and 9 shifts and the sorted result.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d1 import cell, link  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

A0 = [5, 2, 4, 6, 1, 3]


def trace(a):
    a = list(a)
    rows = []
    for i in range(1, len(a)):
        before = list(a)
        x, j, comps, shifts = a[i], i, 0, 0
        while j > 0:
            comps += 1
            if a[j - 1] > x:
                a[j] = a[j - 1]
                j -= 1
                shifts += 1
            else:
                break
        a[j] = x
        rows.append((before, i, j, comps, shifts))
    return rows, a


ROWS, RESULT = trace(A0)
assert RESULT == sorted(A0)
assert sum(r[3] for r in ROWS) == 12 and sum(r[4] for r in ROWS) == 9
assert [r[2] for r in ROWS] == [0, 1, 3, 0, 2]

ALT = ("Six rows of six cells. Row 1, before the pass for i = 1: 5, 2, 4, 6, 1, 3, with 5 shaded and an arrow taking 2 "
       "to the front. Row 2: 2, 5, 4, 6, 1, 3, arrow taking 4 to position 1. Row 3: 2, 4, 5, 6, 1, 3, where 6 stays. "
       "Row 4: 2, 4, 5, 6, 1, 3, arrow taking 1 to the front. Row 5: 1, 2, 4, 5, 6, 3, arrow taking 3 to position 2. "
       "Last row: 1, 2, 3, 4, 5, 6, all shaded. On the right the comparisons and shifts of each pass: 1 and 1, 2 and "
       "1, 1 and 0, 4 and 4, 4 and 3, in total 12 and 9.")

S = 0.36
DY = 0.62


@figure("d1-insertion-sort-trace", size=(FULL * 0.9, 2.9), alt=ALT)
def insertion(c):
    n = len(A0)
    xr = n * S + 0.35
    c.text((xr + 0.45, S + 0.12), "comparisons", pos="center", size="scriptsize")
    c.text((xr + 1.25, S + 0.12), "shifts", pos="center", size="scriptsize")
    for r, (row, i, j, comps, shifts) in enumerate(ROWS):
        y = -r * DY
        for k, v in enumerate(row):
            cell(c, k * S, y, S, k < i, k=0.8, text=str(v), size="footnotesize")
        c.circle((i * S + S / 2, y + S / 2), S * 0.42, color="accent", width=style.CURVE)
        c.label((-0.1, y + S / 2), f"i = {i}", pos="left", size="footnotesize")
        if j < i:
            link(c, (i * S + S / 2, y - 0.02), (j * S + S / 2, y - 0.02), color="accent", bend=0.22, shrink=0.02)
        c.label((xr + 0.45, y + S / 2), str(comps), pos="center", size="footnotesize")
        c.label((xr + 1.25, y + S / 2), str(shifts), pos="center", size="footnotesize")
    y = -len(ROWS) * DY
    for k, v in enumerate(RESULT):
        cell(c, k * S, y, S, True, k=0.8, text=str(v), size="footnotesize")
    c.text((-0.1, y + S / 2), "sorted", pos="left", size="footnotesize")
    c.label((xr + 0.45, y + S / 2), str(sum(r[3] for r in ROWS)), pos="center", size="footnotesize")
    c.label((xr + 1.25, y + S / 2), str(sum(r[4] for r in ROWS)), pos="center", size="footnotesize")
    c.segment((xr, y + S + 0.1), (xr + 1.6, y + S + 0.1), color="muted", width=style.CONSTR)
