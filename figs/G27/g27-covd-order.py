"""G27, Chapter 4, fig:covd-order. Two covers and their orders, from ex:covd-three-intervals and ex:covd-square-cover.

(a) The cover of [0, 1] by U_1 = [0, 1/2), U_2 = (1/3, 5/6), U_3 = (2/3, 1]; filled dots are ends that belong to the
interval, hollow dots ends that do not. (b) Five bricks of the square, two in the lower row and three in the upper
row; each is swollen to the points at sup distance less than 1/16, drawn dashed. The program counts the members
that contain each point of a grid fine enough to meet every cell of the arrangement (step 1/120 on the line, 1/64 in
the square) and checks the orders 1 and 2 and the three points where three sets meet.
"""

from fractions import Fraction

from mhb.figlib import FILL, FULL, figure, tint

# lower end, upper end, lower end open, upper end open; all times 120
INTERVALS = [(0, 60, False, True), (40, 100, True, True), (80, 120, True, False)]
COLOURS = ["series1", "series2", "series3"]


def in_interval(k, j):
    lo, hi, lo_open, hi_open = j
    return (lo < k if lo_open else lo <= k) and (k < hi if hi_open else k <= hi)


LINE_COUNTS = [sum(in_interval(k, j) for j in INTERVALS) for k in range(121)]
assert min(LINE_COUNTS) == 1 and max(LINE_COUNTS) - 1 == 1

H, Q = Fraction(1, 2), Fraction(1, 4)
BRICKS = [(0, H, 0, H), (H, 1, 0, H), (0, Q, H, 1), (Q, 3 * Q, H, 1), (3 * Q, 1, H, 1)]
BRICK_COLOURS = ["series1", "series2", "series2", "series3", "series1"]
D = Fraction(1, 16)


def in_swollen(p, b):
    x0, x1, y0, y1 = b
    return x0 - D < p[0] < x1 + D and y0 - D < p[1] < y1 + D


SQUARE = [(Fraction(i, 64), Fraction(k, 64)) for i in range(65) for k in range(65)]
SQ_COUNTS = [sum(in_swollen(p, b) for b in BRICKS) for p in SQUARE]
assert min(SQ_COUNTS) == 1 and max(SQ_COUNTS) - 1 == 2
TRIPLE = [(Q, H), (H, H), (3 * Q, H)]
assert all(sum(in_swollen(p, b) for b in BRICKS) == 3 for p in TRIPLE)

ALT = ("Two panels. (a) A segment from 0 to 1 with three coloured bars above it: the first from 0 to one half, the "
       "second from one third to five sixths, raised above the others, and the third from two thirds to 1. Filled and "
       "hollow dots show closed and open ends. (b) A square cut into two bricks in the lower row and three in the "
       "upper row, in three colours. Each brick is drawn slightly enlarged with a dashed edge, and three dots on the "
       "middle line mark points where three of the enlarged bricks meet.")


def draw_intervals(c):
    c.segment((0, 0), (1, 0), color="ink", width=0.8)
    for t, name in ((0, "0"), (40, r"\tfrac13"), (60, r"\tfrac12"), (80, r"\tfrac23"), (100, r"\tfrac56"),
                    (120, "1")):
        c.segment((t / 120, -0.03), (t / 120, 0.03), color="ink", width=0.6)
        c.label((t / 120, -0.03), name, pos="below", size="scriptsize")
    for i, (lo, hi, lo_open, hi_open) in enumerate(INTERVALS):
        y = 0.42 if i == 1 else 0.22
        c.segment((lo / 120, y), (hi / 120, y), color=COLOURS[i], width=2.0)
        c.point((lo / 120, y), color=COLOURS[i], hollow=lo_open, r=1.8)
        c.point((hi / 120, y), color=COLOURS[i], hollow=hi_open, r=1.8)
        c.label(((lo + hi) / 240, y), rf"U_{i + 1}", pos="above", size="scriptsize")


@figure("g27-covd-order", size=(FULL * 0.9, 1.6), panels=2, alt=ALT)
def plot(a, b):
    draw_intervals(a)
    a.view(-0.08, 1.08, -0.4, 0.7)
    for br, col in zip(BRICKS, BRICK_COLOURS):
        x0, x1, y0, y1 = (float(t) for t in br)
        b.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, closed=True, fill=tint(col, 0.75),
               layer=FILL)
        b.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.5, closed=True)
        d = float(D)
        u0, u1, v0, v1 = max(x0 - d, 0), min(x1 + d, 1), max(y0 - d, 0), min(y1 + d, 1)
        b.path([(u0, v0), (u1, v0), (u1, v1), (u0, v1)], color=col, width=0.8, dash="dashed", closed=True)
    for p in TRIPLE:
        b.point((float(p[0]), float(p[1])), r=1.7)
    b.view(-0.08, 1.08, -0.08, 1.08)
