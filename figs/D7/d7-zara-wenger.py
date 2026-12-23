"""D7, Chapter 3, fig:zara-wenger. The nine points of F_3^2 and the lines with the directions (1, 0), (1, 1), (1, 2).

The method: the line with the direction (1, z) through (0, s) is y = s + z x modulo 3. The square is a torus, so a line that
leaves it comes back on the other side. The program checks that each line has 3 points, that each point is on one line for
each z, and that two lines share at most one point.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure

LINES = {(z, s): {(x, (s + z * x) % 3) for x in range(3)} for z in range(3) for s in range(3)}
assert all(len(v) == 3 for v in LINES.values())
assert all(sum(p in LINES[z, s] for s in range(3)) == 1 for p in product(range(3), repeat=2) for z in range(3))
assert all(len(u & v) <= 1 for u, v in combinations(LINES.values(), 2))

ALT = ("Three panels, each with the nine points of a 3 by 3 grid and three lines in three styles. In the first the lines are "
       "horizontal. In the second they rise with slope 1, and in the third they fall with slope 1, and a line that leaves "
       "the square comes back on the opposite side.")
STYLE = {0: ("series1", "solid"), 1: ("series2", "dashed"), 2: ("series3", "dotted")}


def pieces(z, s):
    """The parts of the line inside the square with the corners (-1/2, -1/2) and (5/2, 5/2)."""
    slope = -1 if z == 2 else z
    for shift in range(-6, 7, 3):
        pts = []
        for i in range(-50, 251):
            x = i / 100
            y = s + slope * x + shift
            if -0.5 - 1e-9 <= y <= 2.5 + 1e-9:
                pts.append((x, y))
        if len(pts) > 1:
            yield pts[0], pts[-1]


@figure("d7-zara-wenger", size=(FULL, 1.95), panels=3, aspect="equal", alt=ALT)
def wenger(*panels):
    for z, c in enumerate(panels):
        c.polygon([(-0.5, -0.5), (2.5, -0.5), (2.5, 2.5), (-0.5, 2.5)], color="light", width=0.7)
        for s in range(3):
            col, dash = STYLE[s]
            for p, q in pieces(z, s):
                c.segment(p, q, color=col, dash=dash, width=1.6)
            for p in LINES[z, s]:
                assert any(abs((q[0] - p0[0]) * (p[1] - p0[1]) - (q[1] - p0[1]) * (p[0] - p0[0])) < 1e-6
                           for p0, q in pieces(z, s))
        for p in product(range(3), repeat=2):
            c.point(p, r=2.4)
        c.caption = f"$(1, {z})$"
