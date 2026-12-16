"""D2, Chapter 12, fig:lgi-cycle-lemma-proof. The seven rotations of 0 0 2 0 1 3 0 and the one that is a tree.

The method: the program forms the 7 rotations of the word, computes the path p_0 = 1, p_j = p_(j-1) + c_j - 1 of
each, and checks that each path ends at 0 and that exactly one, the rotation 2 0 1 3 0 0 0, stays positive before
its last step, as prop:lgi-lukasiewicz says for k = 1. The paths are drawn in small panels with a dotted line at 0;
the good one is coloured and the others are muted. The tree of the good word is built by the forced steps of the
proof and drawn in the last panel, with the same colour.
"""

from mhb.figlib import FULL, figure, style

WORD = [0, 0, 2, 0, 1, 3, 0]
N = len(WORD)
assert sum(WORD) == N - 1
ROTS = [WORD[r:] + WORD[:r] for r in range(N)]


def path(w):
    p = [1]
    for c in w:
        p.append(p[-1] + c - 1)
    return p


PATHS = [path(w) for w in ROTS]
assert all(p[-1] == 0 for p in PATHS)
GOOD = [r for r, p in enumerate(PATHS) if all(x > 0 for x in p[:-1])]
assert len(GOOD) == 1 and ROTS[GOOD[0]] == [2, 0, 1, 3, 0, 0, 0]
LO = min(min(p) for p in PATHS)
HI = max(max(p) for p in PATHS)
assert (LO, HI) == (-2, 3)


def build(word):
    kids = {i: [] for i in range(len(word))}
    places = [None]
    for i, c in enumerate(word):
        parent = places.pop(0)
        if parent is not None:
            kids[parent].append(i)
        places[:0] = [i] * c
    return kids


KIDS = build(ROTS[GOOD[0]])
POS = {}
NEXT = [0.0]


def place(v, d):
    if not KIDS[v]:
        POS[v] = (NEXT[0], -d)
        NEXT[0] += 1
    else:
        for w in KIDS[v]:
            place(w, d + 1)
        POS[v] = (sum(POS[w][0] for w in KIDS[v]) / len(KIDS[v]), -d)


place(0, 0)
ALT = ("Eight small panels in two rows of four. Seven panels show the paths of the seven rotations of the word 0 0 2 0 1 3 0, "
       "each with its word written below, starting at height 1 and ending at height 0, with a dotted line at height 0. "
       "Six paths are grey and dip to 0 or below before the end. The path of 2 0 1 3 0 0 0 is coloured and stays above 0 "
       "until its last step. The last panel shows its tree: a root with two children, the second of which has one child "
       "with three leaves.")


@figure("d2-lgi-cycle-lemma-proof", size=(FULL, 2.4), alt=ALT)
def rotations(c):
    dx, dy, w, h = 0.15, 0.17, 1.33, 1.45
    for r in range(N):
        ox, oy = (r % 4) * w, -(r // 4) * h
        good = r in GOOD
        col = "series1" if good else "muted"
        base = oy - HI * dy
        c.segment((ox, base), (ox + N * dx, base), color="light", width=style.GRID, dash="dotted")
        p = PATHS[r]
        c.polyline([(ox + j * dx, base + p[j] * dy) for j in range(N + 1)], color=col,
                   width=style.CURVE if good else style.VECTOR)
        for j in range(N + 1):
            c.point((ox + j * dx, base + p[j] * dy), r=1.0, color=col)
        c.label((ox + N * dx / 2, oy - (HI - LO) * dy - 0.2), r"\,".join(str(x) for x in ROTS[r]), pos="center",
                size="scriptsize", color="series1" if good else "ink")
    ox, oy, sx, sy = 3 * w + 0.15, -h + 0.05, 0.16, 0.3
    for v, ws in KIDS.items():
        for u in ws:
            c.segment((ox + POS[v][0] * sx, oy + POS[v][1] * sy), (ox + POS[u][0] * sx, oy + POS[u][1] * sy),
                      color="series1", width=style.VECTOR)
    for v, (x, y) in POS.items():
        c.circle((ox + x * sx, oy + y * sy), 0.06, color="series1", width=style.CTRL, fill="series1!15")
