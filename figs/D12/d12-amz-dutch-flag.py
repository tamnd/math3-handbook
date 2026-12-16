"""D12, Chapter 1, fig:amz-dutch-flag. The four regions of the three-way partition and its invariant.

The array a[1..n] holds the colours red (R), white (W) and blue (B). During the loop of Algorithm amz-dutch-flag,
a[1..lo-1] is red, a[lo..mid-1] is white, a[mid..hi] is not yet looked at, and a[hi+1..n] is blue. The drawing shows
the state after 5 of the 12 passes on the array R B W W R B W R B W R W. The program runs the algorithm on that
array, stops after 5 passes, checks the invariant, and draws that state.
"""

from mhb.figlib import FULL, figure, tint

START = list("RBWWRBWRBWRW")
a = [None] + START[:]          # 1-based, as in the pseudocode
lo, mid, hi = 1, 1, len(START)
passes = 0
while mid <= hi and passes < 5:
    passes += 1
    if a[mid] == "R":
        a[lo], a[mid] = a[mid], a[lo]
        lo, mid = lo + 1, mid + 1
    elif a[mid] == "W":
        mid += 1
    else:
        a[mid], a[hi] = a[hi], a[mid]
        hi -= 1
n = len(START)
assert all(x == "R" for x in a[1:lo]) and all(x == "W" for x in a[lo:mid]) and all(x == "B" for x in a[hi + 1:])
assert (lo, mid, hi) == (2, 5, 11) and hi - mid + 1 == n - passes   # the variant fell by one at each pass
assert sorted(a[1:]) == sorted(START)

FILL = {"R": tint("series5", 0.75), "W": "white", "B": tint("series1", 0.75)}
ALT = ("A row of 12 cells, numbered 1 to 12, coloured red, white or blue. Cell 1 is red; cells 2 and 3 are white; "
       "cells 4 to 9 are grey and hold letters not yet looked at; cells 10 to 12 are blue. Arrows mark lo at cell 2, "
       "mid at cell 4 and hi at cell 9. Braces under the row name the four regions: red, white, unknown and blue.")


@figure("d12-amz-dutch-flag", size=(FULL, 1.6), alt=ALT, aspect="auto")
def flag(c):
    for i in range(1, n + 1):
        x = i - 1
        known = i < mid or i > hi
        fill = FILL[a[i]] if known else tint("muted", 0.8)
        c.polygon([(x, 0), (x + 1, 0), (x + 1, 1), (x, 1)], fill=fill, width=0.5)
        c.text((x + 0.5, 0.5), a[i], pos="center", color="ink" if known else "muted")
        c.text((x + 0.5, 1), str(i), pos="above", size="scriptsize", color="muted")
    for name, i in (("lo", lo), ("mid", mid), ("hi", hi)):
        c.arrow((i - 0.5, 2.05), (i - 0.5, 1.45), width=0.6, color="ink")
        c.label((i - 0.5, 2.05), r"\mathit{" + name + "}", pos="above", color="ink")
    for (i, j, words) in ((1, lo - 1, "red"), (lo, mid - 1, "white"), (mid, hi, "unknown"), (hi + 1, n, "blue")):
        c.brace((j - 0.05, -0.1), (i - 0.95, -0.1), words, math=False, size="scriptsize")
