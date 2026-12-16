"""D12, Chapter 2, fig:srt-partition. The four regions of the array during a partition around the last key.

The upper row is the array a_0, ..., a_7 = 3, 9, 6, 1, 8, 2, 7, 5 at the start of the pass j = 5 of alg:srt-partition,
with the pivot x = 5 at the end. The keys a_0, ..., a_i are at most x, the keys a_(i+1), ..., a_(j-1) are larger than
x, and a_j, ..., a_6 are not yet looked at. The lower row is the result, with the pivot in its final place q = 3. The
method: the program runs the partition, takes the state before the pass j = 5, and checks the invariant there and the
result a_0..a_(q-1) <= x < a_(q+1)..a_7.
"""

from mhb.figlib import FULL, figure, style, tint

A = [3, 9, 6, 1, 8, 2, 7, 5]


def partition(a, stop=None):
    a = list(a)
    x, i = a[-1], -1
    for j in range(len(a) - 1):
        if j == stop:
            return a, i, j
        if a[j] <= x:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[-1] = a[-1], a[i + 1]
    return a, i + 1, None


MID, I, J = partition(A, stop=5)
x = A[-1]
assert (I, J) == (1, 5) and MID == [3, 1, 6, 9, 8, 2, 7, 5]
assert all(v <= x for v in MID[:I + 1]) and all(v > x for v in MID[I + 1:J])
END, Q, _ = partition(A)
assert Q == 3 and END == [3, 1, 2, 5, 8, 6, 7, 9]
assert all(v <= x for v in END[:Q]) and all(v > x for v in END[Q + 1:])

ALT = ("Two rows of eight cells. The upper row 3, 1, 6, 9, 8, 2, 7, 5 is marked in four parts: the cells 3 and 1 "
       "are shaded dark and labelled at most x, the cells 6, 9, 8 are shaded light and labelled greater than x, the "
       "cells 2 and 7 are white and labelled unknown, and the last cell 5 is the pivot x. Arrows mark the positions i "
       "and j. The lower row, the result 3, 1, 2, 5, 8, 6, 7, 9, has the pivot 5 in place q = 3, with the keys at "
       "most 5 to its left and the larger keys to its right.")

CELL, HT = 0.62, 0.42
DARK, LIGHT = tint("accent", 0.5), tint("accent", 0.85)


def row(c, keys, y, fills):
    for k, (v, f) in enumerate(zip(keys, fills)):
        c.polygon([(k * CELL, y), ((k + 1) * CELL, y), ((k + 1) * CELL, y + HT), (k * CELL, y + HT)],
                  color="ink", width=style.CTRL, fill=f)
        c.label(((k + 0.5) * CELL, y + HT / 2), str(v), pos="center", size="footnotesize")


@figure("d12-srt-partition", size=(FULL * 0.75, 2.0), alt=ALT)
def part(c):
    fills = [DARK] * (I + 1) + [LIGHT] * (J - I - 1) + ["white"] * (len(A) - 1 - J) + [tint("ink", 0.8)]
    row(c, MID, 0, fills)
    for lo, hi, t in [(0, I, r"\le x"), (I + 1, J - 1, r"> x"), (J, 6, r"\text{unknown}"), (7, 7, r"x")]:
        c.brace(((hi + 1) * CELL - 0.04, HT + 0.08), (lo * CELL + 0.04, HT + 0.08), label="", amplitude=3)
        c.label(((lo + hi + 1) * CELL / 2, HT + 0.25), t, pos="above", size="footnotesize")
    for k, t in [(I, "i"), (J, "j")]:
        c.arrow(((k + 0.5) * CELL, -0.32), ((k + 0.5) * CELL, -0.04), color="ink", width=style.CTRL)
        c.label(((k + 0.5) * CELL, -0.32), t, pos="below", size="footnotesize", gap=1)
    y = -1.45
    fills = [DARK] * Q + [tint("ink", 0.8)] + [LIGHT] * (len(A) - Q - 1)
    row(c, END, y, fills)
    c.arrow(((Q + 0.5) * CELL, y - 0.32), ((Q + 0.5) * CELL, y - 0.04), color="ink", width=style.CTRL)
    c.label(((Q + 0.5) * CELL, y - 0.32), "q", pos="below", size="footnotesize", gap=1)
    c.label((len(A) * CELL + 0.15, HT / 2), r"\text{during the pass } j = 5", pos="right", size="footnotesize")
    c.label((len(A) * CELL + 0.15, y + HT / 2), r"\text{result}", pos="right", size="footnotesize")
