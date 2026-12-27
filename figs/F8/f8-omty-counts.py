"""F8 Chapter 8, fig:omty-counts. The 13 types of three elements of a dense order.

A type of (x_1, x_2, x_3) in a dense order is an order of the three points with ties allowed: a map from {1, 2, 3}
onto {0, ..., m - 1}, where equal values mean equal points. The program lists these maps, checks that there are
13 = S(3,1) * 1! + S(3,2) * 2! + S(3,3) * 3! = 1 + 6 + 6, and draws each as a small panel: point i at the height of
its level, and points on one level side by side.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

ORDERS = [r for r in product(range(3), repeat=3) if set(r) == set(range(max(r) + 1))]
BY_LEVELS = {m: [r for r in ORDERS if max(r) + 1 == m] for m in (1, 2, 3)}
assert len(ORDERS) == 13 and [len(BY_LEVELS[m]) for m in (1, 2, 3)] == [1, 6, 6]

ROW1 = BY_LEVELS[3]
ROW2 = BY_LEVELS[2] + BY_LEVELS[1]
PW, PH, DX, DY = 0.9, 0.9, 1.15, 1.35

ALT = ("Thirteen small panels in two rows. Each panel shows three points labeled 1, 2 and 3 at one, two or three "
       "heights; points at the same height are equal, and higher points are larger. The top row has the six panels "
       "with three heights. The bottom row has six panels with two heights and one panel with all three points on "
       "one height.")


def panel(c, x0, y0, r):
    c.rounded_rect(x0, y0, x0 + PW, y0 + PH, 0.08, fill=tint("accent", 0.9), color="light", width=0.4)
    for lev in range(max(r) + 1):
        pts = [i for i in range(3) if r[i] == lev]
        for j, i in enumerate(pts):
            x = x0 + PW / 2 + (j - (len(pts) - 1) / 2) * (0.36 if len(pts) == 2 else 0.26) - 0.04
            y = y0 + 0.17 + lev * 0.28
            c.point((x, y), r=1.4)
            c.label((x, y), str(i + 1), pos="right", size="scriptsize", gap=1.5)


@figure("f8-omty-counts", size=(FULL * 0.9, 1.9), alt=ALT)
def counts(c):
    for k, r in enumerate(ROW1):
        panel(c, k * DX, DY, r)
    for k, r in enumerate(ROW2):
        panel(c, k * DX, 0, r)
    c.text((len(ROW2) * DX, DY + PH / 2), "6 types", pos="right", size="footnotesize", gap=2)
    c.text((len(ROW2) * DX, PH / 2), "6 + 1 types", pos="right", size="footnotesize", gap=2)
