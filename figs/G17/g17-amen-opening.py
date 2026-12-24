"""G17, Chapter 7, fig:amen-opening.

Left: a square of 25 points in Z^2 and the 20 edges that leave it. Right: the ball of radius 2 in the tree of F_2 with 17
points and the 36 edges that leave it. The program counts the edges, and it checks |dF| = 2|F| + 2 in the tree.
"""

from mhb.figlib import FULL, figure

N, SHRINK = 5, 0.46
STEP = {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}

SQUARE = {(p, q) for p in range(N) for q in range(N)}
OUT = [((p, q), (p + i, q + j)) for p, q in SQUARE for i, j in STEP.values() if (p + i, q + j) not in SQUARE]
IN = [((p, q), (p + i, q + j)) for p, q in SQUARE for i, j in ((1, 0), (0, 1)) if (p + i, q + j) in SQUARE]
assert (len(SQUARE), len(OUT), len(IN)) == (25, 20, 40)

POS, EDGES, LEVEL, step = {"": (0.0, 0.0)}, [], [""], 1.0
for _ in range(3):
    new = []
    for w in LEVEL:
        for s, (x, y) in STEP.items():
            if not w or s != w[-1].swapcase():
                POS[w + s] = (POS[w][0] + step * x, POS[w][1] + step * y)
                EDGES.append((w, w + s))
                new.append(w + s)
    LEVEL, step = new, step * SHRINK
BALL = [w for w in POS if len(w) <= 2]
LEAVE = [e for e in EDGES if len(e[1]) == 3]
assert len(BALL) == 17 and len(LEAVE) == 36 == 2 * len(BALL) + 2
ALT = ("On the left a square of 25 points in a grid. Five short edges lead out of each side, 20 in all. On the right the "
       "17 points of a tree that are at most two steps from the middle. Three edges lead out of each of the twelve outer "
       "points, 36 in all.")


@figure("g17-amen-opening", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def opening(a, b):
    a.view(-1.1, N + 0.1, -1.1, N + 0.1)
    for p, q in IN:
        a.path([p, q], color="series1", width=0.8)
    for p, q in OUT:
        a.path([p, q], color="series2", width=1.3)
    for p in SQUARE:
        a.point(p, color="series1", r=2.0)
    size = max(x for x, _ in POS.values()) * 1.03
    b.view(-size, size, -size, size)
    for v, w in EDGES:
        out = (v, w) in LEAVE
        b.path([POS[v], POS[w]], color="series2" if out else "series1", width=1.1 if out else 0.8)
    for w in BALL:
        b.point(POS[w], color="series1", r=2.0 if len(w) < 2 else 1.7)
    a.caption, b.caption = r"$\mathbb{Z}^2$: $|F| = 25$, $|\partial F| = 20$", r"$F_2$: $|F| = 17$, $|\partial F| = 36$"
