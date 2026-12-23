"""N16, Chapter 12, fig:flr-opening. The points that one step takes out of a set.

Left: the square [0, 8)^2 and the step (1, 0). Right: the ball of radius 3 in the free group on a and b, and the
multiplication by a on the left. From a word w the edge to wa goes right and the edge to wb goes up. A drawing without
data. The program counts the points that leave: 8 of 64, and 27 of 53.
"""

from mhb.figlib import FULL, figure

SIDE = 8
SQUARE = {(i, j) for i in range(SIDE) for j in range(SIDE)}
OUT = {p for p in SQUARE if (p[0] + 1, p[1]) not in SQUARE}
assert len(SQUARE) == 64 and len(OUT) == 8 and all(i == 7 for i, _ in OUT)

INV = {"a": "A", "A": "a", "b": "B", "B": "b"}
DIR = {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}
RATIO, RADIUS = 0.47, 3
PLACE, EDGES, last = {"": (0.0, 0.0)}, [], [""]
for level in range(RADIUS):
    new = []
    for w in last:
        for x, (dx, dy) in DIR.items():
            if w and INV[w[-1]] == x:
                continue
            p = PLACE[w]
            q = (p[0] + dx * RATIO**level, p[1] + dy * RATIO**level)
            PLACE[w + x] = q
            EDGES.append((p, q))
            new.append(w + x)
    last = new


def times_a(w):
    return w[1:] if w.startswith("A") else "a" + w


LEAVE = {w for w in PLACE if times_a(w) not in PLACE}
assert len(PLACE) == 53 and len(LEAVE) == 27 and len({(round(x, 6), round(y, 6)) for x, y in PLACE.values()}) == 53
assert LEAVE == {w for w in PLACE if len(w) == 3 and w[0] != "A"}

ALT = ("Left, a square of 8 by 8 dots. The last column of 8 dots is dark, and an arrow shows the step to the right. "
       "Right, a tree with four branches at its center and three levels. The 27 dark end points are on the branches "
       "to the right, up and down, and the 9 end points on the left branch are gray.")


@figure("n16-flr-opening", size=(FULL * 0.95, 2.3), panels=2, share=False, alt=ALT)
def opening(left, right):
    for p in sorted(SQUARE):
        left.point(p, color="accent" if p in OUT else "muted", r=2.2 if p in OUT else 1.4)
    left.polygon([(-0.5, -0.5), (7.5, -0.5), (7.5, 7.5), (-0.5, 7.5)], width=0.7)
    left.polygon([(0.5, -0.5), (8.5, -0.5), (8.5, 7.5), (0.5, 7.5)], width=0.6, dash="dashed", color="muted")
    left.arrow((0, -1.1), (1, -1.1), width=0.8)
    left.text((1.3, -1.1), "$(1, 0)$", pos="right", size="scriptsize")
    for p, q in EDGES:
        right.segment(p, q, color="muted", width=0.5)
    for w, p in PLACE.items():
        right.point(p, color="accent" if w in LEAVE else "muted", r=2.0 if w in LEAVE else 1.4)
