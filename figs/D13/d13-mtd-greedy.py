"""D13, Chapter 8, fig:mtd-greedy. A graph with the vertices A(0,0), B(2,0), C(3,1.5), D(1,2.5), E(-1,1.5) and the
weights AD 8, AB 7, BD 6, CD 5, BC 4, DE 3, EA 2. Checked: the greedy algorithm, from the heaviest edge, keeps
8, 7, 5, 3 and rejects 6, 4, 2; each rejected edge closes a cycle with the edges kept before it; the kept edges form
a spanning tree of weight 23, and no spanning tree weighs more (all sets of four edges tested)."""

from itertools import combinations

from mhb.figlib import figure

POS = {"A": (0, 0), "B": (2, 0), "C": (3, 1.5), "D": (1, 2.5), "E": (-1, 1.5)}
W = {("A", "D"): 8, ("A", "B"): 7, ("B", "D"): 6, ("C", "D"): 5, ("B", "C"): 4, ("D", "E"): 3, ("E", "A"): 2}


def acyclic(edges):
    parent = {v: v for v in POS}

    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            return False
        parent[ru] = rv
    return True


KEPT = []
for x in sorted(W, key=W.get, reverse=True):
    if acyclic(KEPT + [x]):
        KEPT.append(x)
assert [W[x] for x in KEPT] == [8, 7, 5, 3]
assert sorted(W[x] for x in W if x not in KEPT) == [2, 4, 6]
assert sum(W[x] for x in KEPT) == 23
assert max(sum(W[x] for x in T) for T in combinations(W, 4) if acyclic(list(T))) == 23

CENTER = (1.0, 1.1)

ALT = ("Two panels with the same graph of five vertices: two at the bottom, one at the upper right, one at the top "
       "and one at the upper left. Seven edges carry the weights 8 (bottom left to top), 7 (bottom edge), 6 (bottom "
       "right to top), 5 (upper right to top), 4 (bottom right to upper right), 3 (top to upper left) and 2 (upper "
       "left to bottom left). Left: all edges are drawn alike. Right: the edges 8, 7, 5 and 3 are thick and form a "
       "spanning tree, and the edges 6, 4 and 2 are dashed.")


def pos_of(p, q):
    import math
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    return math.degrees(math.atan2(my - CENTER[1], mx - CENTER[0]))


@figure("d13-mtd-greedy", size=(4.4, 1.9), panels=2, aspect="equal", alt=ALT)
def greedy(left, right):
    for c, show in ((left, False), (right, True)):
        for x, w in W.items():
            p, q = POS[x[0]], POS[x[1]]
            if not show:
                c.segment(p, q, color="ink", width=0.9)
            elif x in KEPT:
                c.segment(p, q, color="accent", width=2.0)
            else:
                c.segment(p, q, color="muted", width=0.8, dash="dashed")
            c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(w), pos=pos_of(p, q), gap=2.0, size="footnotesize")
        for v, p in POS.items():
            c.point(p, r=2.0)
    left.caption = "the weights"
    right.caption = "the greedy tree, weight 23"
