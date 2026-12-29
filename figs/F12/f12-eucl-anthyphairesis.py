"""F12, Chapter 3, fig:eucl-anthyphairesis. The anthyphairesis of the diagonal and the side of a square drawn
as a strip: from the rectangle of sides sqrt(2) and 1, cut squares on the shorter side as often as they fit,
and go on with the rest. The numbers of squares are 1, 2, 2, 2, ... The program computes the cuts and checks
the numbers and the shrinking sides."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

r2 = math.sqrt(2)
STEPS = 4
# Each item: (x, y, side, horizontal?). The rectangle starts at (0, 0) with width sqrt(2) and height 1.
squares = []
x, y, w, h = 0.0, 0.0, r2, 1.0
counts = []
for _ in range(STEPS):
    if w >= h:
        k = int(w // h)
        for i in range(k):
            squares.append((x + i * h, y, h))
        x, w = x + k * h, w - k * h
    else:
        k = int(h // w)
        for i in range(k):
            squares.append((x, y + i * w, w))
        y, h = y + k * w, h - k * w
    counts.append(k)
assert counts == [1, 2, 2, 2]
sides = [q[2] for q in squares]
assert math.isclose(sides[0], 1.0) and math.isclose(sides[1], r2 - 1) and math.isclose(sides[3], 3 - 2 * r2)
assert all(sides[i + 2] < sides[i] / 2 for i in range(0, len(sides) - 2, 2))
REST = (x, y, w, h)

ALT = ("A rectangle of width the square root of 2 and height 1, cut into squares. One square of side 1 fills "
       "the left part. The rest, a strip of width the square root of 2 minus 1, holds two squares of that side "
       "one above the other. The small rest holds two smaller squares, and the next rest two smaller still. "
       "Each square except the two smallest carries its step number, and a small rectangle is left over.")

COLORS = ["series1", "series2", "series3", "series4"]


@figure("f12-eucl-anthyphairesis", size=(3.6, 2.5), aspect="equal", alt=ALT)
def draw(cv):
    step = [0, 1, 1, 2, 2, 3, 3]
    for (qx, qy, a), k in zip(squares, step):
        cv.region([(qx, qy), (qx + a, qy), (qx + a, qy + a), (qx, qy + a)], color=COLORS[k])
        cv.polygon([(qx, qy), (qx + a, qy), (qx + a, qy + a), (qx, qy + a)], color="ink", width=style.VECTOR)
    for (qx, qy, a), k in list(zip(squares, step))[:5]:
        cv.label((qx + a / 2, qy + a / 2), str(k + 1), pos="center", size="footnotesize")
    cv.polygon([(0, 0), (r2, 0), (r2, 1), (0, 1)], color="ink", width=style.CURVE)
    cv.brace((0, 1.0), (r2, 1.0), r"\sqrt{2}", amplitude=5)
    cv.brace((0, 0), (0, 1.0), "1", amplitude=5)
