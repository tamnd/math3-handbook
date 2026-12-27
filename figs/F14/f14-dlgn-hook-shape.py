"""F14, Chapter 12, fig:dlgn-hook-shape. Two diagrams and the region of 2 rows and 1 column.

The program checks that the box (3, 2) is not in (5, 3, 1, 1) and is in (4, 2, 2), and that the region has all other boxes
of the two diagrams that it should have.
"""

from mhb.figlib import FULL, figure, style, tint

P, Q = 2, 1
SHAPES = ((5, 3, 1, 1), (4, 2, 2))


def boxes(s):
    return {(i, j) for i, r in enumerate(s) for j in range(r)}


def allowed(b):
    return b[0] < P or b[1] < Q


assert all(allowed(b) for b in boxes(SHAPES[0]))
assert {b for b in boxes(SHAPES[1]) if not allowed(b)} == {(P, Q)}

ALT = ("Two pictures of a shaded region that consists of two rows, open to the right, and one column, open below. In the left "
       "picture the diagram with rows 5, 3, 1, 1 lies in the region. In the right picture the diagram with rows 4, 2, 2 has one "
       "box outside the region, in row 3 and column 2. This box is marked with a cross.")
W, H = 6.4, 5.0


@figure("f14-dlgn-hook-shape", size=(FULL * 0.85, 1.9), alt=ALT)
def draw(a):
    for x0, s in ((0.0, SHAPES[0]), (8.2, SHAPES[1])):
        a.polygon([(x0, 0), (x0 + W, 0), (x0 + W, -P), (x0 + Q, -P), (x0 + Q, -H), (x0, -H)],
                  fill=tint("accent", 0.85), color="white", width=0.1)
        a.path([(x0 + W, 0), (x0, 0), (x0, -H)], color="muted", width=style.AXIS)
        a.path([(x0 + W, -P), (x0 + Q, -P), (x0 + Q, -H)], color="accent", width=style.VECTOR, dash="dashed")
        for i, j in sorted(boxes(s)):
            x, y = x0 + j, -i
            a.path([(x, y), (x + 1, y), (x + 1, y - 1), (x, y - 1)], closed=True, color="ink", width=style.VECTOR)
            if not allowed((i, j)):
                m = 0.22
                a.segment((x + m, y - m), (x + 1 - m, y - 1 + m), color="accent", width=style.CURVE)
                a.segment((x + m, y - 1 + m), (x + 1 - m, y - m), color="accent", width=style.CURVE)
