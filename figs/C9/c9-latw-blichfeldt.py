"""C9, Chapter 10, fig:latw-blichfeldt. Blichfeldt's lemma for Z^2: cut a disc by the grid and move the pieces.

The disc has centre (0.35, 0.6) and radius 0.7, so its area is 0.49 pi = 1.539, more than the area 1 of a cell.
The program cuts a polygon of 720 sides for the disc by the unit squares, moves each piece into [0, 1]^2, and
asserts that the areas of the pieces add up to the area of the disc (to 1e-4) and that 7 pieces have positive area.
On a grid of 400 x 400 points of the cell it asserts that no point is covered three times, and that the share of
points covered twice, an estimate of the area of the overlap, is 0.5396. It must be at least 1.539 - 1 = 0.539,
since no point is covered three times and the union lies in a cell of area 1.
"""

from math import cos, floor, pi, sin

from mhb.figlib import figure, style

CX, CY, R = 0.35, 0.6, 0.7
DISC = [(CX + R * cos(2 * pi * k / 720), CY + R * sin(2 * pi * k / 720)) for k in range(720)]


def clip(poly, axis, value, keep_below):
    """Sutherland-Hodgman: the part of a polygon on one side of the line x_axis = value."""
    out = []
    for i, p in enumerate(poly):
        q = poly[(i + 1) % len(poly)]
        pin = (p[axis] <= value) == keep_below
        qin = (q[axis] <= value) == keep_below
        if pin:
            out.append(p)
        if pin != qin:
            t = (value - p[axis]) / (q[axis] - p[axis])
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def area(poly):
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))) / 2


PIECES = []
for i in range(-1, 2):
    for j in range(-1, 2):
        poly = DISC
        for axis, value, below in ((0, i, False), (0, i + 1, True), (1, j, False), (1, j + 1, True)):
            poly = clip(poly, axis, value, below) if poly else []
        if poly and area(poly) > 1e-9:
            PIECES.append(((i, j), poly))
assert len(PIECES) == 7
TOTAL = sum(area(p) for _, p in PIECES)
assert abs(TOTAL - 0.49 * pi) < 1e-4 and abs(0.49 * pi - 1.539) < 1e-3


def cover(x, y):
    return sum((x + i - CX) ** 2 + (y + j - CY) ** 2 <= R * R for i in range(-1, 2) for j in range(-1, 2))


N = 400
COUNTS = [cover((a + 0.5) / N, (b + 0.5) / N) for a in range(N) for b in range(N)]
TWICE = sum(k == 2 for k in COUNTS) / N ** 2
assert max(COUNTS) == 2 and abs(TWICE - 0.5396) < 5e-4

ALT = ("Two panels. Left: a disc drawn over the square grid, cut by the grid lines into seven pieces: a large "
       "middle piece and six smaller ones in the cells around it. Right: the seven pieces moved into one unit "
       "square. They cover it with overlaps, and the overlaps are darker.")


def grid(c, x0, x1, y0, y1):
    for x in range(floor(x0) + 1, floor(x1) + 1):
        c.segment((x, y0), (x, y1), color="muted", width=style.CONSTR)
    for y in range(floor(y0) + 1, floor(y1) + 1):
        c.segment((x0, y), (x1, y), color="muted", width=style.CONSTR)


@figure("c9-latw-blichfeldt", size=(4.6, 2.3), panels=2, alt=ALT)
def blichfeldt(a, b):
    a.view(-0.55, 1.25, -0.3, 1.5)
    grid(a, -0.55, 1.25, -0.3, 1.5)
    for _, poly in PIECES:
        a.path(poly, color="accent", width=style.CTRL, closed=True, fill="accent", opacity=0.3)
    a.circle((CX, CY), R, color="accent", width=style.VECTOR)
    a.caption = "the pieces of the disc"
    b.view(-0.25, 1.25, -0.3, 1.2)
    b.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.VECTOR)
    for (i, j), poly in PIECES:
        b.path([(x - i, y - j) for x, y in poly], color="accent", width=style.CTRL, closed=True, fill="accent",
               opacity=0.3)
    b.caption = "moved into one cell"
