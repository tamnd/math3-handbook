"""N6, Chapter 5, fig:lint-refinement. Two forms of one simple function with the same area.

phi = 1_[0, 2] + 2 * 1_[1, 3]. Left: the two terms as blocks, the second stacked on the first where they overlap.
Right: the standard form with the values 1, 3, 2 on [0, 1), [1, 2], (2, 3]. The program checks that both pictures
have the area 6 and that the heights agree at the midpoints of the three pieces.
"""

from mhb.figlib import FULL, figure

LEFT = [[(0, 0), (2, 0), (2, 1), (0, 1)],
        [(1, 1), (2, 1), (2, 0), (3, 0), (3, 2), (2, 2), (2, 3), (1, 3)]]
RIGHT = [(0, 1, 1), (1, 2, 3), (2, 3, 2)]


def area(pts):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))) / 2


assert area(LEFT[0]) + area(LEFT[1]) == 6
assert sum((b - a) * v for a, b, v in RIGHT) == 6
for a, b, v in RIGHT:
    x = (a + b) / 2
    assert (1 if x <= 2 else 0) + (2 if x >= 1 else 0) == v

ALT = ("Two panels. Left: a block of height 1 over the interval from 0 to 2, and a second block of height 2 over "
       "the interval from 1 to 3, which sits on top of the first block where they overlap. Right: three columns "
       "of heights 1, 3 and 2 over the intervals from 0 to 1, 1 to 2 and 2 to 3.")


@figure("n6-lint-refinement", size=(FULL * 0.9, 2.0), panels=2, aspect="auto", alt=ALT)
def refinement(a, b):
    for p in (a, b):
        p.axes(0, 3.2, 0, 3.3, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1, 2, 3], over=0.2)
    a.region(LEFT[0], color="series1", k=0.6, edge="series1", width=0.6)
    a.region(LEFT[1], color="series2", k=0.6, edge="series2", width=0.6)
    a.label((1, 0.5), r"1 \cdot 2", pos="center", size="footnotesize")
    a.label((2.5, 1), r"2 \cdot 2", pos="center", size="footnotesize")
    for (x0, x1, v), c in zip(RIGHT, ("series3", "series4", "series5")):
        b.region([(x0, 0), (x1, 0), (x1, v), (x0, v)], color=c, k=0.6, edge=c, width=0.6)
        b.label(((x0 + x1) / 2, v / 2), str(v), pos="center", size="footnotesize")
    a.caption = r"$1 \cdot 2 + 2 \cdot 2 = 6$"
    b.caption = r"$1 + 3 + 2 = 6$"
