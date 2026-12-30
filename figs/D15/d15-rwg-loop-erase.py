"""D15, Chapter 5, fig:rwg-loop-erase. A walk on the 4 x 4 grid and its loop-erasure.

The program checks that the walk has 14 steps, each between grid neighbours, that it closes loops at (1, 1) and at
(2, 1), and that the chronological loop-erasure is the path of 6 steps (0,0), (1,0), (1,1), (2,1), (2,2), (2,3),
(3,3).
"""

from mhb.figlib import figure, style

WALK = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 2), (1, 2), (1, 1), (2, 1), (3, 1), (3, 2), (2, 2), (2, 1), (2, 2),
        (2, 3), (3, 3)]
assert len(WALK) - 1 == 14
assert all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(WALK, WALK[1:]))


def erase(walk):
    """Chronological loop-erasure: on a return to a point of the path, cut the path back to that point."""
    path, loops = [], []
    for x in walk:
        if x in path:
            loops.append(x)
            path = path[:path.index(x) + 1]
        else:
            path.append(x)
    return path, loops


LE, LOOPS = erase(WALK)
assert LE == [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (2, 3), (3, 3)]
assert LOOPS == [(1, 1), (2, 1)]

ALT = ("A 4 by 4 grid of points in light lines. A grey walk starts at the lower left corner (0, 0) and ends at the "
       "upper right corner (3, 3). It goes right to (1, 0), up to (1, 1), around the square through (0, 1), (0, 2) "
       "and (1, 2) back to (1, 1), then right to (3, 1), up to (3, 2), left to (2, 2), down to (2, 1), up again to "
       "(2, 2), and up and right to (3, 3). A black path, the loop-erasure, goes from (0, 0) through (1, 0), (1, 1), "
       "(2, 1), (2, 2) and (2, 3) to (3, 3).")

S = 0.62


def P(q):
    return (S * q[0], S * q[1])


@figure("d15-rwg-loop-erase", size=(0.7 * 5.3, 2.4), aspect="equal", alt=ALT)
def draw(c):
    for i in range(4):
        c.segment(P((i, 0)), P((i, 3)), color="light", width=style.CONSTR)
        c.segment(P((0, i)), P((3, i)), color="light", width=style.CONSTR)
    c.path([P(q) for q in WALK], color="muted", width=1.4)
    c.path([P(q) for q in LE], color="ink", width=2.2)
    for i in range(4):
        for j in range(4):
            c.point(P((i, j)), r=1.5, color="muted")
    c.point(P((0, 0)), r=2.4)
    c.point(P((3, 3)), r=2.4)
    c.label(P((0, 0)), "(0, 0)", pos="below left", size="footnotesize", gap=3.0)
    c.label(P((3, 3)), "(3, 3)", pos="above right", size="footnotesize", gap=3.0)
