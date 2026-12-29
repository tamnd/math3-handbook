"""D13, Chapter 7, fig:ocx-labels. The union of the six falling chains of Pi_4, with the label of each cover, for the
atoms in the order 12, 13, 14, 23, 24, 34 and the label lambda(x, y) = min{a : x join j_a = y}. Checked: the 15
partitions of {1, 2, 3, 4} and their joins; each cover gets a label; 18 maximal chains, of which exactly 6 have
weakly falling words and exactly 1 a strictly increasing word (0 < 12 < 123 < 1, word 1, 2, 3); the drawn covers
and their labels are exactly the covers of the 6 falling chains; the drawing has no crossing segments."""

from itertools import combinations

from mhb.figlib import figure


def partitions(s):
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for p in partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]
        yield p + [{first}]


PARTS = [frozenset(frozenset(b) for b in p) for p in partitions((1, 2, 3, 4))]


def join(p, q):
    blocks = [set(b) for b in p]
    for b in q:
        hit = [x for x in blocks if x & b]
        blocks = [x for x in blocks if not x & b] + [set().union(b, *hit)]
    return frozenset(frozenset(b) for b in blocks)


def refines(p, q):
    return all(any(b <= c for c in q) for b in p)


def rank(p):
    return 4 - len(p)


def name(p):
    if rank(p) == 0:
        return r"\hat{0}"
    if rank(p) == 3:
        return r"\hat{1}"
    blocks = sorted((sorted(b) for b in p if len(b) > 1), key=lambda b: (-len(b), b))
    return "|".join("".join(map(str, b)) for b in blocks)


BOT = next(p for p in PARTS if rank(p) == 0)
ATOMS = sorted((p for p in PARTS if rank(p) == 1), key=name)
assert [name(a) for a in ATOMS] == ["12", "13", "14", "23", "24", "34"]
COV = [(p, q) for p in PARTS for q in PARTS if refines(p, q) and rank(q) == rank(p) + 1]
LAB = {(p, q): min(a + 1 for a, j in enumerate(ATOMS) if join(p, j) == q) for p, q in COV}
CHAINS = [(BOT, a, b, c) for a in ATOMS for b in PARTS if (a, b) in LAB for c in PARTS if (b, c) in LAB]
WORD = {ch: tuple(LAB[ch[i], ch[i + 1]] for i in range(3)) for ch in CHAINS}
FALL = [ch for ch in CHAINS if all(w[i] >= w[i + 1] for w in [WORD[ch]] for i in range(2))]
RISE = [ch for ch in CHAINS if all(w[i] < w[i + 1] for w in [WORD[ch]] for i in range(2))]
assert len(CHAINS) == 18 and len(FALL) == 6 and len(RISE) == 1 and WORD[RISE[0]] == (1, 2, 3)
assert sorted(WORD[ch] for ch in FALL) == [(3, 2, 1), (4, 3, 1), (5, 2, 1), (5, 4, 1), (6, 2, 1), (6, 4, 1)]
EDGES = sorted({(ch[i], ch[i + 1]) for ch in FALL for i in range(3)}, key=lambda e: (rank(e[0]), name(e[0]), name(e[1])))
assert len(EDGES) == 14

BY = {name(p): p for p in PARTS}
ROW1, ROW2, XS = ["23", "14", "34", "24"], ["14|23", "134", "234", "13|24"], (-1.65, -0.55, 0.55, 1.65)
AT = {BOT: (0.0, 0.0), BY[r"\hat{1}"]: (0.0, 3.6)}
AT.update({BY[n]: (x, 1.2) for n, x in zip(ROW1, XS)})
AT.update({BY[n]: (x, 2.4) for n, x in zip(ROW2, XS)})
assert {p for e in EDGES for p in e} == set(AT)


def cross(e, f):
    (a, b), (c, d) = [AT[v] for v in e], [AT[v] for v in f]

    def s(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return s(a, b, c) * s(a, b, d) < 0 and s(c, d, a) * s(c, d, b) < 0


assert not any(cross(e, f) for e, f in combinations(EDGES, 2))
OFF = 0.13


def spot(e):
    """The place of the label of the cover e: OFF to the right of a point of the segment, nearer to its end that
    is not 0 or 1, where the segments of a fan are farther apart."""
    (x0, y0), (x1, y1) = AT[e[0]], AT[e[1]]
    dx, dy = x1 - x0, y1 - y0
    n = (dx * dx + dy * dy) ** 0.5
    px, py = (dy / n, -dx / n) if dy > 0 else (-dy / n, dx / n)
    t = 0.64 if e[0] == BOT else 0.36 if rank(e[1]) == 3 else 0.5
    return x0 + t * dx + OFF * px, y0 + t * dy + OFF * py


def dist(q, e):
    (ax, ay), (bx, by) = AT[e[0]], AT[e[1]]
    t = max(0.0, min(1.0, ((q[0] - ax) * (bx - ax) + (q[1] - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
    return ((q[0] - ax - t * (bx - ax)) ** 2 + (q[1] - ay - t * (by - ay)) ** 2) ** 0.5


assert all(dist(spot(e), f) > 2.2 * OFF for e in EDGES for f in EDGES if f != e)

ALT = ("A part of the partition lattice Pi_4 in four rows. At the bottom is 0, the partition into single points. "
       "The second row holds the atoms 23, 14, 34 and 24, the third row the partitions 14|23, 134, 234 and 13|24, "
       "and the top is 1. Segments join 0 to the four atoms with the labels 4, 3, 6, 5. Segments join 23 to 14|23 "
       "with label 3, 14 to 134 with label 2, 34 to 134 with label 2, 34 to 234 with label 4, 24 to 234 with label "
       "4, and 24 to 13|24 with label 2. The four partitions of the third row are joined to 1 with label 1. Each of "
       "the six paths from the bottom to the top has falling labels.")


@figure("d13-ocx-labels", size=(3.4, 3.0), aspect="equal", alt=ALT)
def draw(c):
    for p, q in EDGES:
        c.segment(AT[p], AT[q], width=0.6, color="muted")
        c.label(spot((p, q)), str(LAB[p, q]), pos="center", color="accent", size="scriptsize")
    for p, (x, y) in AT.items():
        if rank(p) in (0, 3):
            pos = "below" if rank(p) == 0 else "above"
        else:
            pos = "left" if x < 0 else "right"
        c.point((x, y), label=name(p), pos=pos, r=1.8, color="ink", lcolor="ink", size="scriptsize")
