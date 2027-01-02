"""C21, Chapter 3, fig:nfix-sperner-doors. A Sperner labeling of V_6 for n = 2, its doors and its paths.

The labeling LAB was found by a random search (seed 1) among the Sperner labelings with the bottom labels
0, 0, 1, 0, 1, 1, 1. The program checks that LAB is a Sperner labeling (each label lies in the support of its point),
that the side v_2 = 0 has three doors (sides with the labels 0 and 1), that there are exactly five fully labeled cells,
that every cell has at most two doors, and that the doors join the cells into paths with no cycle: the walk from
each bottom door ends at a fully labeled cell, and the two fully labeled cells that no such walk reaches are the two
ends of one path. The walk in accent is the walk from the leftmost bottom door.
"""

import itertools
import math

from mhb.figlib import figure

K = 6
S3 = math.sqrt(3) / 2
LAB = {(0, 0, 6): 2, (0, 1, 5): 2, (0, 2, 4): 2, (0, 3, 3): 1, (0, 4, 2): 1, (0, 5, 1): 2, (0, 6, 0): 1,
       (1, 0, 5): 0, (1, 1, 4): 2, (1, 2, 3): 2, (1, 3, 2): 0, (1, 4, 1): 0, (1, 5, 0): 1, (2, 0, 4): 2,
       (2, 1, 3): 0, (2, 2, 2): 0, (2, 3, 1): 0, (2, 4, 0): 1, (3, 0, 3): 0, (3, 1, 2): 2, (3, 2, 1): 1,
       (3, 3, 0): 0, (4, 0, 2): 0, (4, 1, 1): 0, (4, 2, 0): 1, (5, 0, 1): 2, (5, 1, 0): 0, (6, 0, 0): 0}
PTS = [(a, b, K - a - b) for a in range(K + 1) for b in range(K + 1 - a)]
assert set(LAB) == set(PTS) and all(v[LAB[v]] > 0 for v in PTS)


def kuhn_cells():
    """The Kuhn cells of V_K, each as its three points v, found from the chains in the coordinates y."""
    out = []
    for z1 in range(K + 1):
        for z2 in range(z1, K + 1):
            for pi in ((1, 2), (2, 1)):
                ys = [(z1, z2)]
                for c in pi:
                    y = list(ys[-1])
                    y[c - 1] += 1
                    ys.append(tuple(y))
                if all(0 <= a <= b <= K for a, b in ys):
                    out.append(tuple((a, b - a, K - b) for a, b in ys))
    return out


CELLS = kuhn_cells()
assert len(CELLS) == K * K
DOORS = {}
for ci, c in enumerate(CELLS):
    for e in itertools.combinations(c, 2):
        if {LAB[e[0]], LAB[e[1]]} == {0, 1}:
            DOORS.setdefault(frozenset(e), []).append(ci)
FULL = [ci for ci, c in enumerate(CELLS) if sorted(LAB[v] for v in c) == [0, 1, 2]]
BOTTOM = sorted((d for d in DOORS if all(v[2] == 0 for v in d)), key=lambda d: min(v[1] for v in d))
assert len(BOTTOM) == 3 and len(FULL) == 5
assert all(len(cs) == (1 if d in BOTTOM else 2) for d, cs in DOORS.items())
CELL_DOORS = {ci: [d for d, cs in DOORS.items() if ci in cs] for ci in range(len(CELLS))}
assert all(len(ds) <= 2 and (len(ds) == 1) == (ci in FULL) for ci, ds in CELL_DOORS.items() if ds)


def walk(door, ci):
    """From a door into the cell ci: the list of doors and cells passed, up to a fully labeled cell or the outside."""
    seq = [door, ci]
    while ci not in FULL:
        door = [d for d in CELL_DOORS[ci] if d != door][0]
        nxt = [c for c in DOORS[door] if c != ci]
        seq.append(door)
        if not nxt:
            return seq
        ci = nxt[0]
        seq.append(ci)
    return seq


PATHS = [walk(d, DOORS[d][0]) for d in BOTTOM]
assert all(seq[-1] in FULL for seq in PATHS)
REACHED = {seq[-1] for seq in PATHS}
LEFT = [f for f in FULL if f not in REACHED]
assert len(REACHED) == 3 and len(LEFT) == 2
D0 = CELL_DOORS[LEFT[0]][0]  # the only door of the fully labeled cell LEFT[0]
OTHER = [LEFT[0]] + walk(D0, [c for c in DOORS[D0] if c != LEFT[0]][0])
assert OTHER[-1] == LEFT[1]
# no cycles: every cell with a door lies on one of the four paths
ON_PATH = {x for s in PATHS + [OTHER] for x in s if isinstance(x, int)}
assert ON_PATH == {ci for ci, ds in CELL_DOORS.items() if ds}


def P(v):
    return (v[1] + v[2] / 2, v[2] * S3)


def centre(x):
    """The center of a cell (an int) or the midpoint of a door (a frozenset)."""
    pts = [P(v) for v in (CELLS[x] if isinstance(x, int) else x)]
    return (sum(a for a, _ in pts) / len(pts), sum(b for _, b in pts) / len(pts))


def route(s, outside=True):
    pts = [centre(x) for x in s]
    if outside and isinstance(s[0], frozenset):
        a = pts[0]
        pts.insert(0, (a[0], a[1] - 0.45))
    return pts


ALT = ("A large triangle cut into 36 small triangles, with a label 0, 1 or 2 at each of its 28 grid points. The sides "
       "of the small triangles with the labels 0 and 1 are thick; three of them lie on the bottom side. Five small "
       "triangles with all three labels are shaded. An accent line enters through the leftmost bottom door, passes "
       "from triangle to triangle through thick sides, and ends in a shaded triangle. Gray lines show the other "
       "paths: two more from the bottom side to shaded triangles, and one that joins two shaded triangles.")


@figure("c21-nfix-sperner-doors", size=(3.4, 3.1), alt=ALT)
def sperner_doors(p):
    p.view(-0.6, K + 0.6, -0.8, K * S3 + 0.5)
    for ci in FULL:
        p.region([P(v) for v in CELLS[ci]], color="accent")
    for c in CELLS:
        p.polygon([P(v) for v in c], color="muted", width=0.5)
    for d in DOORS:
        a, b = list(d)
        p.segment(P(a), P(b), color="ink", width=1.8)
    for s in PATHS[1:] + [OTHER]:
        p.path(route(s), color="muted", width=0.9)
    p.path(route(PATHS[0]), color="accent", width=1.3, arrow="->")
    for v in PTS:
        p.point(P(v), r=1.2)
        p.label(P(v), str(LAB[v]), pos="below" if v[2] == 0 else 90, gap=2.0, size="footnotesize")
