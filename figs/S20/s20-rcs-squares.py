"""S20, Chapter 7, fig:rcs-squares (04-rcs-patterns.md).

Squares of sides 1, 1, 2, 3, 5, 8. Start with the unit square [0,1]^2 and put each new square along the long side of
the rectangle so far: right, top, right, top, right. The rectangles are 2x1, 2x3, 5x3, 5x8 and 13x8. The code checks
that the squares do not overlap and fill the 13 x 8 rectangle: the areas add up to 104 = 8 * 13.
"""
from mhb.figlib import FULL, figure

F = [1, 1, 2, 3, 5, 8]
sq = [(0, 0, 1)]
w, h = 1, 1
for s in F[1:]:
    assert s == max(w, h)
    if w <= h:
        sq.append((w, 0, s))
        w += s
    else:
        sq.append((0, h, s))
        h += s
assert (w, h) == (13, 8) and sum(s * s for *_, s in sq) == w * h == 104
cells = set()
for x, y, s in sq:
    for i in range(s):
        for j in range(s):
            assert (x + i, y + j) not in cells
            cells.add((x + i, y + j))
assert len(cells) == 104


@figure("s20-rcs-squares", size=(FULL * 0.6, 1.7), alt="A rectangle of 13 by 8, filled with squares. Two small squares of side 1 lie side by side in the lower left corner. A square of side 2 lies on top of them, a square of side 3 to their right, a square of side 5 on top of all these, and a square of side 8 to the right of everything. Each square shows its side length.")
def squares(c):
    for i, (x, y, s) in enumerate(sq):
        c.region([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="accent",
                 k=0.5 + 0.08 * (i % 2) + 0.05 * i, edge="ink", width=0.6)
        c.label((x + s / 2, y + s / 2), str(s), pos="center", size="footnotesize" if s < 3 else "normalsize")
    c.brace((0, 8.25), (13, 8.25), "13", size="footnotesize")
    c.brace((13.25, 8), (13.25, 0), "8", size="footnotesize")
