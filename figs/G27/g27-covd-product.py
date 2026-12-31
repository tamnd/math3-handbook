"""G27, Chapter 4, fig:covd-product. A product of two covers of order 1.

(a) The cover of [0, 1] by J_1 = [0, 1/2), J_2 = (1/3, 5/6), J_3 = (2/3, 1], of order 1. (b) The nine boxes J_a x J_b
in the square. The program counts the boxes that contain each point of the grid of step 1/120, which meets every cell
of the arrangement since all ends are multiples of 1/120, and checks that the largest count is 4, so the order is 3,
and that the point (2/5, 2/5) lies in four boxes.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

# lower end, upper end, lower end open, upper end open; all times 120
INTERVALS = [(0, 60, False, True), (40, 100, True, True), (80, 120, True, False)]
COLOURS = ["series1", "series2", "series3"]


def in_interval(k, j):
    lo, hi, lo_open, hi_open = j
    return (lo < k if lo_open else lo <= k) and (k < hi if hi_open else k <= hi)


MEMBER = [[in_interval(k, j) for j in INTERVALS] for k in range(121)]
assert max(sum(m) for m in MEMBER) == 2
BOX_COUNTS = [sum(MEMBER[i]) * sum(MEMBER[k]) for i in range(121) for k in range(121)]
assert min(BOX_COUNTS) == 1 and max(BOX_COUNTS) == 4
P = Fraction(2, 5)
assert sum(in_interval(P * 120, j) for j in INTERVALS) == 2

ALT = ("Two panels. (a) A segment from 0 to 1 with three coloured bars above it: the first from 0 to one half, the "
       "second from one third to five sixths, raised above the others, and the third from two thirds to 1. (b) The "
       "unit square covered by nine overlapping translucent boxes, the products of the three intervals. A dot near "
       "the lower left marks a point that lies in four boxes.")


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
        c.label(((lo + hi) / 240, y), rf"J_{i + 1}", pos="above", size="scriptsize")


@figure("g27-covd-product", size=(FULL * 0.9, 1.6), panels=2, alt=ALT)
def plot(a, b):
    draw_intervals(a)
    a.view(-0.08, 1.08, -0.4, 0.7)
    for i, ji in enumerate(INTERVALS):
        for k, jk in enumerate(INTERVALS):
            x0, x1, y0, y1 = ji[0] / 120, ji[1] / 120, jk[0] / 120, jk[1] / 120
            col = COLOURS[(i + k) % 3]
            b.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=col, width=0.6, closed=True,
                   fill=tint(col, 0.6), opacity=0.35)
    b.point((float(P), float(P)), r=1.8)
    b.view(-0.08, 1.08, -0.08, 1.08)
