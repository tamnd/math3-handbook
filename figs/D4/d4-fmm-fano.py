"""D4, Chapter 1, fig:fmm-fano. The Fano plane has no property B.

The points are 0, ..., 6 and the lines are the seven triples {i, i + 1, i + 3} modulo 7. The program finds a map of
these labels onto the usual drawing (three corners, three midpoints, the center; six straight lines and the circle).
Panel (a) draws the plane. Panel (b) colors the line {0, 1, 3} blue and the other four points red: the red points
hold no line, so the blue line is the only monochromatic one. The program checks, over all 128 colorings, that each
has a monochromatic line and that the least number of monochromatic lines is 1.
"""

import math
from itertools import permutations

from mhb.figlib import FULL, figure

LINES = [frozenset({i, (i + 1) % 7, (i + 3) % 7}) for i in range(7)]
for col in range(128):
    red = {x for x in range(7) if col >> x & 1}
    assert any(L <= red or not (L & red) for L in LINES)
MIN = min(sum(L <= {x for x in range(7) if c >> x & 1} or not (L & {x for x in range(7) if c >> x & 1})
              for L in LINES) for c in range(128))
assert MIN == 1

R = 1.0
CORNER = [(R * math.cos(math.radians(90 + 120 * i)), R * math.sin(math.radians(90 + 120 * i))) for i in range(3)]
MID = [((CORNER[(i + 1) % 3][0] + CORNER[(i + 2) % 3][0]) / 2, (CORNER[(i + 1) % 3][1] + CORNER[(i + 2) % 3][1]) / 2)
       for i in range(3)]
SPOT = CORNER + MID + [(0.0, 0.0)]          # spots 0-2 corners, 3-5 midpoints (3 opposite corner 0), 6 center
DRAWN = [frozenset({(i + 1) % 3, (i + 2) % 3, 3 + i}) for i in range(3)]       # the sides
DRAWN += [frozenset({i, 6, 3 + i}) for i in range(3)]                          # the medians
CIRCLE = frozenset({3, 4, 5})
DRAWN.append(CIRCLE)
MAP = next(s for s in permutations(range(7)) if {frozenset(s[x] for x in D) for D in DRAWN} == set(LINES))
WHERE = {MAP[spot]: SPOT[spot] for spot in range(7)}      # label -> position
BLUE = LINES[0]
assert BLUE == {0, 1, 3}
RED = set(range(7)) - BLUE
assert not any(L <= RED for L in LINES) and sum(not (L & RED) for L in LINES) == 1

ALT = ("Two panels with the Fano plane: seven points, a triangle with its three corners, the midpoints of its sides "
       "and its center, joined by six straight lines and the inscribed circle. (a) The plane with labels 0 to 6. "
       "(b) The points 0, 1 and 3 and their line are blue, the other four points are red, and no red line exists.")


def draw(c, color_of=None):
    for D in DRAWN:
        lab = {MAP[s] for s in D}
        col = "muted"
        if color_of and lab == BLUE:
            col = "series1"
        if D == CIRCLE:
            c.circle((0, 0), R / 2, color=col, width=1.4 if col != "muted" else 0.7)
        else:
            pts = sorted((SPOT[s] for s in D), key=lambda p: (p[0], p[1]))
            c.segment(pts[0], pts[-1], color=col, width=1.4 if col != "muted" else 0.7)
    for lab, p in WHERE.items():
        ang = 90 if p == (0.0, 0.0) else math.degrees(math.atan2(p[1], p[0]))
        col = color_of(lab) if color_of else "ink"
        c.point(p, str(lab), pos=ang if p != (0.0, 0.0) else 60, color=col, r=2.6)


@figure("d4-fmm-fano", size=(FULL, 2.4), panels=2, alt=ALT)
def fano(a, b):
    draw(a)
    a.caption = r"lines $\{i, i + 1, i + 3\}$ modulo 7"
    draw(b, lambda x: "series1" if x in BLUE else "series2")
    b.caption = r"one monochromatic line, $\{0, 1, 3\}$"
