"""D7, Chapter 12, fig:hcon-iteration. The tree of containers for the nine triples x < y < x + y in {1, ..., 7}, with b = 4, r = 1
and E = 5. Checked: the algorithm of the container lemma is run here for all 61 independent sets; the degree condition holds at
each use; the first step gives seven containers, and ten containers are left at the end, each with fewer than 5 triples."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from itertools import combinations  # noqa: E402

V = frozenset(range(1, 8))
H = [frozenset((x, y, x + y)) for x in V for y in V if x < y and x + y in V]
K, B, R, E = 3, 4, 1, 5


def degree(edges, t):
    return sum(1 for e in edges if t <= e)


def inside(box):
    return [e for e in H if e <= box]


def container(box, edges, member):
    """The container of the set `member` in the set box of vertices, as in the proof of the lemma."""
    order, n, e0 = sorted(box), len(box), len(edges)
    b = min(B, n)
    for j in range(1, K + 1):
        for t in combinations(order, j):
            assert degree(edges, frozenset(t)) * R * n ** (j - 1) <= b ** (j - 1) * e0
    g, out = [frozenset(e) for e in edges], set()
    for i in range(K, 0, -1):
        def full(t, new, i=i):
            m = K - i + 1
            return 2 * degree(new, t) * R * n ** (m + len(t) - 1) > 2 ** m * b ** (m + len(t) - 1) * e0

        still, new, yes, no = list(g), [], set(), set()
        while still and (i == 1 or len(yes) < b):
            v = max(order, key=lambda u: degree(still, frozenset([u])))
            if v in member:
                yes.add(v)
                new += [e - {v} for e in still if v in e]
            else:
                no.add(v)
            still = [e for e in still if v not in e]
            still = [e for e in still if not any(full(frozenset(t), new) for j in range(1, i) for t in combinations(sorted(e), j))]
        out |= no
        if len(no) * 2 ** (K * (K + 1)) >= R:
            return box - out
        g = new
    raise AssertionError("no container")


FREE = [s for k in range(8) for s in map(frozenset, combinations(sorted(V), k)) if not inside(s)]
PARENT, HELD = {}, {}
for s in FREE:
    box = V
    while len(inside(box)) >= E:
        small = container(box, inside(box), s)
        assert s <= small < box
        assert PARENT.setdefault(small, box) == box
        box = small
    HELD[box] = HELD.get(box, 0) + 1


def word(box):
    return "".join(map(str, sorted(box)))


LAST = {word(f): (len(inside(f)), m) for f, m in HELD.items()}
assert len(H) == 9 and len(FREE) == 61 and len(LAST) == 10
assert LAST == {"14567": (3, 8), "234567": (4, 5), "24567": (2, 9), "34567": (1, 12), "4567": (0, 16), "12457": (2, 1),
                "12467": (2, 1), "1247": (0, 4), "13567": (2, 1), "1357": (0, 4)}
FIRST = {word(f) for f, box in PARENT.items() if box == V}
assert FIRST == {"14567", "234567", "24567", "34567", "4567", "124567", "134567"}
X = {"1234567": 5.4, "124567": 1.1, "12457": 0.0, "1247": 1.1, "12467": 2.2, "14567": 3.4, "24567": 4.5, "4567": 5.6, "34567": 6.7,
     "234567": 7.8, "134567": 9.4, "13567": 8.9, "1357": 10.0}
assert {word(f) for f in PARENT} | {"1234567"} == set(X)

ALT = ("A tree over a scale from 0 to 9. The point 1234567 is at the height 9. Seven lines go down from it, to "
       "124567 and 134567 at the height 5, 234567 at 4, 14567 at 3, 24567 at 2, 34567 at 1 and 4567 at 0. The points "
       "at the heights 9 and 5 are hollow, and a dashed line marks the height 5. Lines go down from 124567 to 12457 "
       "and 12467 at 2 and to 1247 at 0, and from 134567 to 13567 at 2 and to 1357 at 0.")


@figure("d7-hcon-iteration", size=(FULL, 3.0), aspect="auto", alt=ALT)
def draw(c):
    at = {word(f): (X[word(f)], len(inside(f))) for f in list(PARENT) + [V]}
    c.axes(-1.0, 10.6, -0.6, 9.4, xlabel="", ylabel="", xticks=[], yticks=[0, 1, 2, 3, 4, 5, 9], origin=(-1.0, -0.6), over=0)
    c.polyline([(-1.0, E), (10.6, E)], color="muted", width=style.CTRL, dash="dashed")
    for f, box in PARENT.items():
        c.polyline([at[word(box)], at[word(f)]], color="muted", width=style.CTRL)
    for w, (x, y) in at.items():
        done = w in LAST
        c.point((x, y), color="accent" if done else "ink", hollow=not done, r=2.4)
        c.label((x, y), w, pos="below" if done else ("above" if w == "1234567" else ("left" if x < 5 else "right")),
                size="scriptsize", halo=True)
