"""D2, Chapter 12, fig:lgi-degrees. The 12 words with the letters 2, 1, 0, 0 in three classes of rotations.

The method: the program lists the 12 distinct arrangements of 2, 1, 0, 0, groups them into classes of rotations,
and checks that there are three classes of four words and that each class holds exactly one Łukasiewicz word of a
tree (p_j > 0 before the last letter, as in prop:lgi-lukasiewicz). Each row shows a class, with the tree word
coloured, and the tree of that word, built by the forced steps of the proof, drawn at the right in the same colour.
"""

from itertools import permutations

from mhb.figlib import FULL, figure, style

WORDS = sorted(set(permutations([2, 1, 0, 0])), reverse=True)
assert len(WORDS) == 12


def is_tree(w):
    p = 1
    for j, c in enumerate(w):
        p += c - 1
        if p <= 0 and j < len(w) - 1:
            return False
    return p == 0


CLASSES = []
seen = set()
for w in WORDS:
    if w in seen:
        continue
    cls = [w[r:] + w[:r] for r in range(4)]
    seen |= set(cls)
    CLASSES.append(cls)
assert len(CLASSES) == 3 and all(len(set(cl)) == 4 for cl in CLASSES)
assert all(sum(is_tree(w) for w in cl) == 1 for cl in CLASSES)
TREES = [next(w for w in cl if is_tree(w)) for cl in CLASSES]
assert sorted(TREES) == [(1, 2, 0, 0), (2, 0, 1, 0), (2, 1, 0, 0)]


def layout(word):
    kids = {i: [] for i in range(len(word))}
    places = [None]
    for i, c in enumerate(word):
        parent = places.pop(0)
        if parent is not None:
            kids[parent].append(i)
        places[:0] = [i] * c
    pos, nxt = {}, [0.0]

    def place(v, d):
        if not kids[v]:
            pos[v] = (nxt[0], -d)
            nxt[0] += 1
        else:
            for u in kids[v]:
                place(u, d + 1)
            pos[v] = (sum(pos[u][0] for u in kids[v]) / len(kids[v]), -d)

    place(0, 0)
    return kids, pos


COLS = ["series1", "series2", "series3"]
ALT = ("Three rows. Each row lists four words made of the letters 2, 1, 0, 0 that are rotations of one another; one word "
       "in each row is coloured, and the tree it encodes is drawn at the right of the row. The coloured words are 2 1 0 0, "
       "2 0 1 0 and 1 2 0 0, and their trees are a root with two children of which the first has one child, a root with "
       "two children of which the second has one child, and a path from the root to a node with two leaves.")


@figure("d2-lgi-degrees", size=(FULL * 0.85, 2.0), alt=ALT)
def degrees(c):
    for i, cl in enumerate(CLASSES):
        y = -i * 0.75
        col = COLS[i]
        for r, w in enumerate(cl):
            good = is_tree(w)
            x = r * 0.85
            if good:
                c.rounded_rect(x - 0.33, y - 0.15, x + 0.33, y + 0.15, 0.06, color=col, fill=f"{col}!12",
                               width=style.CTRL)
            c.label((x, y), r"\;".join(str(a) for a in w), pos="center", size="footnotesize",
                    color=col if good else "ink")
        kids, pos = layout(TREES[i])
        ox, oy, sx, sy = 3.7, y + 0.2, 0.25, 0.2
        for v, us in kids.items():
            for u in us:
                c.segment((ox + pos[v][0] * sx, oy + pos[v][1] * sy), (ox + pos[u][0] * sx, oy + pos[u][1] * sy),
                          color=col, width=style.VECTOR)
        for v, (px, py) in pos.items():
            c.circle((ox + px * sx, oy + py * sy), 0.055, color=col, width=style.CTRL, fill=f"{col}!15")
