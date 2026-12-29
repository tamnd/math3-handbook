"""F10, Chapter 3, fig:shfs-colimit. The coproduct 1 + 1 on the discrete space {p, q}, by stages and as sheaves.

The site is the poset of the open sets of X = {p, q}, with the open cover topology. The coproduct of two copies of
the terminal sheaf in presheaves has the two elements 0 and 1 (the two copies) at each open set. The program computes
its associated sheaf as P^{++}, checks the sizes (2, 2, 2, 2) and (1, 2, 2, 4) at (empty, {p}, {q}, X), and reads off
each element of P^{++}(X) as the pair of its copies on p and on q: the four pairs (0, 0), (1, 1), (0, 1), (1, 0).
"""

from mhb.figlib import FULL, figure

from _shfs import Presheaf, Site, box_exit, is_sheaf, plus, poset_leq, sizes

E, A, B, X = "e", "p", "q", "X"
OPENS = (E, A, B, X)
SETS = {E: frozenset(), A: frozenset("p"), B: frozenset("q"), X: frozenset("pq")}


def leq(u, v):
    return SETS[u] <= SETS[v]


assert all(leq(u, v) == poset_leq(OPENS, ((E, A), (E, B), (A, X), (B, X)))(u, v) for u in OPENS for v in OPENS)
SITE = Site(OPENS, leq, lambda S, u: frozenset().union(*(SETS[v] for v in S)) == SETS[u])

P = Presheaf({u: [0, 1] for u in OPENS}, lambda x, u, v: x)
P2 = plus(SITE, plus(SITE, P))
COLS = (sizes(SITE, P), sizes(SITE, P2))
assert COLS == ((2, 2, 2, 2), (1, 2, 2, 4))
assert not is_sheaf(SITE, P) and is_sheaf(SITE, P2)


def copy_on(z, point):
    """The copy that an element z of P^{++}(X) takes on the point: its value in P at the open set {point}."""
    inner = dict(dict(z)[point])          # an element of P^+({point}): a family on the sieve of {point}
    return inner[point]


PAIRS = [(copy_on(z, A), copy_on(z, B)) for z in P2.sets[X]]
assert sorted(PAIRS) == [(0, 0), (0, 1), (1, 0), (1, 1)]
# The image of the copy i under the unit is the constant pair (i, i).
CONSTANT = [(i, i) for i in (0, 1)]
NEW = [pq for pq in PAIRS if pq not in CONSTANT]
assert sorted(NEW) == [(0, 1), (1, 0)]

ALT = ("Two diamonds of four boxes, for the open sets: the empty set at the bottom, p and q in the middle, X at the "
       "top. The two copies are two colors. Left: each box has one dot of each color, and at X each element is a "
       "pair of dots of one color. Right: the empty set has one grey dot, p and q have one dot of each color, and X "
       "has four pairs of dots: two of one color, and two new pairs with one dot of each color.")

AT = {E: (0.0, 0.0), A: (-0.85, 0.9), B: (0.85, 0.9), X: (0.0, 1.8)}
TEX = {E: r"\varnothing", A: r"\{p\}", B: r"\{q\}", X: "X"}
SIDE = {E: "left", A: "left", B: "right", X: "left"}
COPY = ("series1", "series2")
HW, HH, DS, GS = 0.68, 0.16, 0.11, 0.20


def box(c, u, items):
    """items: a list of elements, each a tuple of colors; a pair is drawn as two dots joined by a line."""
    x, y = AT[u]
    c.rounded_rect(x - HW, y - HH, x + HW, y + HH, 0.05, color="ink", width=0.5)
    w = sum(DS * (len(it) - 1) for it in items) + GS * (len(items) - 1)
    assert w < 2 * HW - 0.1
    t = x - w / 2
    for it in items:
        pts = [(t + DS * k, y) for k in range(len(it))]
        if len(it) == 2:
            c.segment(pts[0], pts[1], color="muted", width=0.5)
        for q, col in zip(pts, it):
            c.point(q, color=col, r=1.6)
        t += DS * (len(it) - 1) + GS
    sx = x - HW if SIDE[u] == "left" else x + HW
    c.label((sx, y), TEX[u], pos=SIDE[u], size="footnotesize", gap=2.5)


def diamond(c, contents):
    c.view(-1.95, 1.95, -0.3, 2.1)
    for a, b in ((E, A), (E, B), (A, X), (B, X)):
        c.segment(box_exit(AT[a], AT[b], HW, HH, 0.0), box_exit(AT[b], AT[a], HW, HH, 0.0), color="muted",
                  width=0.5)
    for u in OPENS:
        box(c, u, contents[u])


@figure("f10-shfs-colimit", size=(FULL, 1.75), panels=2, alt=ALT)
def colimit(left, right):
    by_stages = {u: [(COPY[0],), (COPY[1],)] for u in (E, A, B)}
    by_stages[X] = [(COPY[i], COPY[i]) for i in (0, 1)]
    assert [len(by_stages[u]) for u in OPENS] == list(COLS[0])
    diamond(left, by_stages)
    left.caption = "by stages"
    sheaf = {E: [("muted",)], A: [(COPY[0],), (COPY[1],)], B: [(COPY[0],), (COPY[1],)],
             X: [(COPY[i], COPY[j]) for i, j in CONSTANT + NEW]}
    assert [len(sheaf[u]) for u in OPENS] == list(COLS[1])
    diamond(right, sheaf)
    right.caption = "as sheaves"
