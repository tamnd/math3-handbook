"""S20, Chapter 3, fig:gau-pinwheel (02-gau-triangular.md).

The square of side 2n + 1 = 7 for n = 3. One rectangle of n by n + 1 unit squares sits at the top left; three more
are its turns through 90, 180 and 270 degrees about the centre (3.5, 3.5). Each rectangle is split into two
staircases of T_3 = 6 squares, dark and light. The middle unit square is left over. The program checks that the
pieces tile the 7 by 7 square.
"""
from mhb.figlib import FULL, figure

n = 3
S = 2 * n + 1
# the rectangle at the top left: columns 0..n-1, rows n..2n; column i has i + 1 dark squares from its top
base_dark = {(i, S - 1 - j) for i in range(n) for j in range(i + 1)}
base_light = {(i, y) for i in range(n) for y in range(n, S)} - base_dark


def turn(cell, t):
    x, y = cell
    for _ in range(t):           # a quarter turn of the cell about the centre of the big square
        x, y = S - 1 - y, x
    return (x, y)


dark = [{turn(c, t) for c in base_dark} for t in range(4)]
light = [{turn(c, t) for c in base_light} for t in range(4)]
middle = {(n, n)}
allc = set().union(*dark, *light, middle)
assert all(len(d) == len(l) == n * (n + 1) // 2 for d, l in zip(dark, light))
assert sum(len(d) + len(l) for d, l in zip(dark, light)) + 1 == S * S == 8 * 6 + 1 and len(allc) == S * S


@figure("s20-gau-pinwheel", size=(2.6, 2.6), alt="A square of 7 by 7 small squares. Four rectangles of 3 by 4 squares lie round the middle square like the blades of a windmill. Each rectangle is split into a dark staircase and a light staircase of 6 squares each, and the middle square has its own colour.")
def pinwheel(c):
    for t in range(4):
        for x, y in dark[t]:
            c.region([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="accent", k=0.45, edge="ink")
        for x, y in light[t]:
            c.region([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="accent", k=0.88, edge="ink")
    c.region([(n, n), (n + 1, n), (n + 1, n + 1), (n, n + 1)], color="muted", k=0.6, edge="ink")
    for t in range(4):           # the thick outline of each rectangle
        cs = dark[t] | light[t]
        xs, ys = [x for x, _ in cs], [y for _, y in cs]
        x0, x1, y0, y1 = min(xs), max(xs) + 1, min(ys), max(ys) + 1
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=1.4)
