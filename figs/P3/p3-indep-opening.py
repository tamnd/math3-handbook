"""P3, Chapter 3, fig:indep-opening. The runs of heads in 2^14 fair tosses, against the curves log2 n and 2 log2 n.

(a) The first 64 tosses (Python's random with seed 6) as a strip of squares, a head filled; the longest run of heads
among them is marked. (b) The same sequence of N = 2^14 = 16384 tosses, drawn against log2 n. Each run of heads that
ends at toss n is a dot at height its length; the staircase is the longest run L_n of the first n tosses. The line
log2 n is solid and the line 2 log2 n dashed: the staircase follows the first, and no run comes near the second. The
program checks that L_n is within 4 of log2 n for n >= 64 and that no run is longer than 2 log2 n for n >= 16.
Dots of one height in the same 0.04 bucket of log2 n overlap on the page, so only the first of them is drawn.
"""

import math
import random

from mhb.figlib import FULL, figure

N = 1 << 14
rng = random.Random(6)
xs = [rng.random() < 0.5 for _ in range(N)]
runs = []            # (n, r): a run of r heads ends at toss n
cur, best, stair = 0, 0, []
for n, h in enumerate(xs, start=1):
    if h:
        cur += 1
    else:
        if cur:
            runs.append((n - 1, cur))
        cur = 0
    best = max(best, cur)
    stair.append(best)
if cur:
    runs.append((N, cur))
for n in range(64, N + 1):
    assert abs(stair[n - 1] - math.log2(n)) <= 4
assert all(r <= 2 * math.log2(n) for n, r in runs if n >= 16)
cur = b64 = end64 = 0
for i, h in enumerate(xs[:64]):
    cur = cur + 1 if h else 0
    if cur > b64:
        b64, end64 = cur, i
LONG = range(end64 - b64 + 1, end64 + 1)

ALT = ("Two panels. (a) A strip of 64 squares in four rows, filled for heads, with the longest run of heads framed. "
       "(b) Against log2 n from 0 to 14, many dots at small heights for the runs of heads, a rising staircase for "
       "the longest run so far that follows the solid line y = log2 n, and a dashed line y = 2 log2 n far above.")


@figure("p3-indep-opening", size=(FULL, 2.3), panels=2, share=False, aspect="auto", ratios=(1, 1.3), alt=ALT)
def opening(a, b):
    for i, h in enumerate(xs[:64]):
        x, y = i % 16, 3 - i // 16
        a.polygon([(x, y), (x + 0.86, y), (x + 0.86, y + 0.86), (x, y + 0.86)],
                  fill="accent" if h else None, color="muted", width=0.4)
    for i in LONG:
        x, y = i % 16, 3 - i // 16
        a.polygon([(x - 0.07, y - 0.07), (x + 0.93, y - 0.07), (x + 0.93, y + 0.93), (x - 0.07, y + 0.93)],
                  color="ink", width=1.0)
    a.text((0, -0.55), "toss 1", pos="right", size="footnotesize")
    a.text((15.86, -0.55), "toss 64", pos="left", size="footnotesize")
    a.caption = rf"the first $64$ tosses, longest run ${b64}$"
    b.axes(0, 14.6, 0, 29, xlabel=r"\log_2 n", ylabel="", xticks=[2, 4, 6, 8, 10, 12, 14], yticks=[5, 10, 15, 20, 25],
           origin=(0, 0), over=0.05)
    dots = {}
    for n, r in runs:
        if n >= 2:
            dots.setdefault((r, round(math.log2(n) / 0.04)), (math.log2(n), r))
    b.points(list(dots.values()), color="muted", r=0.5)
    pts, last = [], None
    for n in range(1, N + 1):
        if stair[n - 1] != last:
            if last is not None:
                pts.append((math.log2(n), last))
            pts.append((math.log2(n), stair[n - 1]))
            last = stair[n - 1]
    pts.append((14, last))
    b.path(pts, color="accent", width=1.0)
    b.segment((0, 0), (14, 14), color="ink", width=0.6)
    b.segment((0, 0), (14, 28), color="ink", width=0.6, dash="dashed")
    b.label((14, 14), r"\log_2 n", pos="right", size="footnotesize")
    b.label((14, 28), r"2\log_2 n", pos="right", size="footnotesize")
    b.label((10, stair[1023]), "L_n", pos="above left", size="footnotesize", color="accent")
    b.caption = r"$2^{14}$ tosses, seed $6$"
