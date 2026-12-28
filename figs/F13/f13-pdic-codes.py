"""F13, Chapter 11, fig:pdic-codes. The code of the text as a tree of codes (round) and terms (square).
"""

from mhb.figlib import FULL, figure

Z = ()   # a code is a tuple of terms (index, argument), as in the package examples/F13/veblen


def cmp(x, y):
    for s, t in zip(x, y):
        if c := cmp_term(s, t):
            return c
    return (len(x) > len(y)) - (len(x) < len(y))


def cmp_term(s, t):
    c = cmp(s[0], t[0])
    return cmp(s[1], t[1]) if c == 0 else cmp(s[1], (t,)) if c < 0 else cmp((s,), t[1])


def phi(a, b):
    return b if len(b) == 1 and cmp(b[0][0], a) > 0 else ((a, b),)


def add(x, y):
    return tuple(t for t in x if cmp_term(t, y[0]) >= 0) + y if y else x


ONE = phi(Z, Z)
TWO = add(ONE, ONE)
W = phi(Z, ONE)


CODE = add(phi(ONE, add(phi(TWO, Z), ONE)), W)


def size(x):
    return sum(1 + size(a) + size(b) for a, b in x)


assert size(CODE) == 8 and [cmp_term(CODE[0], CODE[1])] == [1]
NAME = {Z: "0", ONE: "1", TWO: "2", W: r"\omega", add(phi(TWO, Z), ONE): r"\varphi_2(0)+1", CODE: r"\varphi_1(\varphi_2(0)+1)+\omega"}

NODES, EDGES = [], []   # nodes: [kind, level, place, code]; edges: (from, to)
LEAF = [0.0]


def grow(x, level):
    """Put the code x and all below it into the lists; return the number of its node."""
    me = len(NODES)
    NODES.append(["code", level, None, x])
    terms = []
    for a, b in x:
        t = len(NODES)
        NODES.append(["term", level + 1, None, (a, b)])
        kids = [grow(a, level + 2), grow(b, level + 2)]
        NODES[t][2] = sum(NODES[k][2] for k in kids) / 2
        EDGES.extend((t, k) for k in kids)
        terms.append(t)
    EDGES.extend((me, t) for t in terms)
    if terms:
        NODES[me][2] = (NODES[terms[0]][2] + NODES[terms[-1]][2]) / 2
    else:
        NODES[me][2] = LEAF[0]
        LEAF[0] += 1
    return me


grow(CODE, 0)
assert sum(n[0] == "term" for n in NODES) == 8 and sum(n[0] == "code" for n in NODES) == 17
assert all(n[3] in NAME for n in NODES if n[0] == "code")
DEEP = max(n[1] for n in NODES)
assert DEEP == 6

HI = 3.5
ALT = ("A tree that grows downward. Round vertices are codes with their values beside them, and colored squares are terms. The root has two squares below it. The left square has the index 1 on the left, and on the right the argument, "
       "the first value of the function with index 2, plus 1. This argument has two squares: one with the index 2 and the argument 0, and one with the index 0 and the argument 0. The index 2 has two squares, since it is 1 plus 1. "
       "The right square of the root has the index 0 on the left and the argument 1 on the right. There are eight squares, and each branch ends in a code 0, a white circle.")


@figure("f13-pdic-codes", size=(FULL, HI), alt=ALT)
def codes(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    x0, x1, y0, y1 = 0.6, w - 0.6, 0.65, h - 0.3
    pos = [(x0 + (x1 - x0) * p / (LEAF[0] - 1), y1 - (y1 - y0) * lev / DEEP) for _, lev, p, _ in NODES]
    for i, j in EDGES:
        c.segment(pos[i], pos[j], color="muted", width=0.7)
    for (kind, _, _, x), (px, py) in zip(NODES, pos):
        if kind == "term":
            s = 0.13
            c.polygon([(px - s, py - s), (px + s, py - s), (px + s, py + s), (px - s, py + s)], fill="accent", color="accent", width=0.4, layer=4)
        elif x == Z:
            c.point((px, py), hollow=True, r=2.2)
            c.label((px, py - 0.35), "0", pos="center", size="footnotesize", color="muted")
        else:
            c.point((px, py), r=2.4)
            left = any(pos[a][0] > px for a, b in EDGES if pos[b] == (px, py))   # beside the vertex, away from the line that comes from above
            c.label((px + (-0.1 if left else 0.1), py + 0.1), NAME[x], pos="left" if left else "right", size="small")
