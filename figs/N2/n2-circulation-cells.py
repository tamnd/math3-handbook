"""N2, Chapter 13, fig:green-circulation-cells.

The idea of Green's theorem. A region made of the squares of a grid of side 1/2: five squares in the bottom row, four
in the middle row and two in the top row. Each square carries four short arrows along its sides, counterclockwise.
On a side that two squares share, the two arrows point in opposite directions. The bold curve is the boundary of
the union, with the arrows that remain in colour.

The method: the program lists the directed sides of all squares, removes each side together with its reverse, and
checks that what remains is one closed counterclockwise curve of 16 sides that encloses the area 11/4.
"""

from collections import Counter

from mhb.figlib import figure

S = 0.5
CELLS = [(i, 0) for i in range(5)] + [(i, 1) for i in range(4)] + [(1, 2), (2, 2)]


def sides(i, j):
    x0, y0, x1, y1 = i * S, j * S, (i + 1) * S, (j + 1) * S
    return [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]


ALL = [e for c in CELLS for e in sides(*c)]
COUNT = Counter(ALL)
OUTER = [e for e in ALL if (e[1], e[0]) not in COUNT]
assert all(v == 1 for v in COUNT.values())
assert len(OUTER) == 16
NEXT = {e[0]: e[1] for e in OUTER}
assert len(NEXT) == 16
LOOP = [OUTER[0][0]]
while True:
    q = NEXT[LOOP[-1]]
    if q == LOOP[0]:
        break
    LOOP.append(q)
assert len(LOOP) == 16
AREA = sum(LOOP[k][0] * LOOP[(k + 1) % 16][1] - LOOP[(k + 1) % 16][0] * LOOP[k][1] for k in range(16)) / 2
assert abs(AREA - len(CELLS) * S * S) < 1e-12 and abs(AREA - 11 / 4) < 1e-12
ALT = ("A region made of eleven small squares of a grid: five in the bottom row, four in the middle row and two in "
       "the top row. Inside each square, four short arrows run along its sides counterclockwise. On each side that "
       "two squares share, two arrows lie side by side and point in opposite directions. The outline of the region "
       "is drawn bold, and the arrows along it are in colour.")


@figure("n2-circulation-cells", size=(3.6, 2.2), alt=ALT)
def cells(c):
    c.region(LOOP, color="accent", k=0.9)
    e, m = 0.06, 0.13
    for (i, j) in CELLS:
        for (p, q) in sides(i, j):
            dx, dy = (q[0] - p[0]) / S, (q[1] - p[1]) / S
            nx, ny = -dy, dx
            a = (p[0] + m * dx + e * nx, p[1] + m * dy + e * ny)
            b = (q[0] - m * dx + e * nx, q[1] - m * dy + e * ny)
            outer = (p, q) in OUTER
            c.arrow(a, b, color="accent" if outer else "muted", width=0.9 if outer else 0.6)
    c.polygon(LOOP, color="ink", width=1.4)
