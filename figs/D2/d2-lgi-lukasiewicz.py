"""D2, Chapter 12, fig:lgi-lukasiewicz. A plane tree, its preorder and its Łukasiewicz path.

The method: the program builds the plane tree from the word 3 0 2 0 1 0 1 1 0 by the forced steps of the proof of
prop:lgi-lukasiewicz (each node fills the first open place and opens its children), numbers the nodes in preorder,
and checks that reading the tree back in preorder gives the same word. It computes p_j = p_(j-1) + c_j - 1 from
p_0 = 1 and checks that p_j > 0 for j < 9 and p_9 = 0. Leaves sit at consecutive places and a parent above the mean
of its children. A node and the step of its letter share a colour, one colour for each number of children.
"""

from mhb.figlib import FULL, figure, style

WORD = [3, 0, 2, 0, 1, 0, 1, 1, 0]


def build(word):
    kids = {i: [] for i in range(len(word))}
    open_places = [None]
    for i, c in enumerate(word):
        parent = open_places.pop(0)
        if parent is not None:
            kids[parent].append(i)
        open_places[:0] = [i] * c
    assert not open_places
    return kids


KIDS = build(WORD)


def preorder(v):
    out = [v]
    for w in KIDS[v]:
        out += preorder(w)
    return out


assert preorder(0) == list(range(9)) and [len(KIDS[v]) for v in preorder(0)] == WORD
P = [1]
for c in WORD:
    P.append(P[-1] + c - 1)
assert all(p > 0 for p in P[:-1]) and P[-1] == 0

POS = {}
NEXT = [0.0]


def place(v, depth):
    if not KIDS[v]:
        POS[v] = (NEXT[0], -depth)
        NEXT[0] += 1
    else:
        for w in KIDS[v]:
            place(w, depth + 1)
        xs = [POS[w][0] for w in KIDS[v]]
        POS[v] = (sum(xs) / len(xs), -depth)


place(0, 0)
COL = {0: "series1", 1: "series2", 2: "series3", 3: "series4"}
ALT = ("Left: a plane tree with nine nodes numbered 1 to 9 in preorder. The root 1 has the children 2, 3 and 7; 3 has the "
       "children 4 and 5; 5 has the child 6; 7 has the child 8 and 8 has the child 9. Below it is the word 3 0 2 0 1 0 1 1 0. "
       "Right: a lattice path over j from 0 to 9 with the heights 1, 3, 2, 3, 2, 2, 1, 1, 1, 0. Nodes and steps are coloured "
       "by the number of children, from 0 to 3.")


@figure("d2-lgi-lukasiewicz", size=(FULL, 2.2), alt=ALT)
def lukasiewicz(c):
    sx, sy = 0.42, 0.5
    for v, ws in KIDS.items():
        for w in ws:
            (x0, y0), (x1, y1) = POS[v], POS[w]
            c.segment((x0 * sx, y0 * sy), (x1 * sx, y1 * sy), color="ink", width=style.VECTOR)
    for v, (x, y) in POS.items():
        col = COL[WORD[v]]
        c.circle((x * sx, y * sy), 0.13, color=col, width=style.VECTOR, fill=f"{col}!15")
        c.label((x * sx, y * sy), str(v + 1), pos="center", size="scriptsize")
    for i, ch in enumerate(WORD):
        c.label((0.35 + i * 0.22, -2.2), str(ch), pos="center", size="footnotesize", color=COL[ch])
    ox, dx, dy = 2.9, 0.24, 0.42
    c.arrow((ox, -1.9), (ox + 9.6 * dx, -1.9), color="ink", width=style.AXIS)
    c.arrow((ox, -1.9), (ox, -1.9 + 3.6 * dy), color="ink", width=style.AXIS)
    c.label((ox + 9.6 * dx, -1.9), "j", pos="right", size="footnotesize")
    c.label((ox, -1.9 + 3.6 * dy), "p_j", pos="above", size="footnotesize")
    for k in range(1, 4):
        c.label((ox - 0.05, -1.9 + k * dy), str(k), pos="left", size="scriptsize")
    for j in (0, 9):
        c.label((ox + j * dx, -1.98), str(j), pos="below", size="scriptsize")
    for j in range(9):
        col = COL[WORD[j]]
        c.segment((ox + j * dx, -1.9 + P[j] * dy), (ox + (j + 1) * dx, -1.9 + P[j + 1] * dy), color=col,
                  width=style.CURVE)
    for j in range(10):
        c.point((ox + j * dx, -1.9 + P[j] * dy), r=1.3)
