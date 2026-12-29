"""D13, Chapter 3, fig:odm-intervals. The poset a < c, a < d, a < e, b < d, b < e, c < e and the intervals that the
proof of Fishburn's theorem gives. The script computes the down-sets and the intervals and checks that x < y exactly
when r(x) < l(y)."""

from mhb.figlib import figure

ELEMS = "abcde"
LESS = {("a", "c"), ("a", "d"), ("a", "e"), ("b", "d"), ("b", "e"), ("c", "e")}
assert all((x, z) in LESS for x, y in LESS for w, z in LESS if y == w)
DOWN = {x: frozenset(y for y in ELEMS if (y, x) in LESS) for x in ELEMS}
CHAIN = sorted(set(DOWN.values()), key=len)
assert all(CHAIN[i] < CHAIN[i + 1] for i in range(len(CHAIN) - 1))
L = {x: CHAIN.index(DOWN[x]) + 1 for x in ELEMS}
R = {x: max(j + 1 for j, d in enumerate(CHAIN) if x not in d) for x in ELEMS}
assert [(L[x], R[x]) for x in ELEMS] == [(1, 1), (1, 2), (2, 3), (3, 4), (4, 4)]
assert all(((x, y) in LESS) == (R[x] < L[y]) for x in ELEMS for y in ELEMS if x != y)
COVERS = [(x, y) for x, y in LESS if not any((x, z) in LESS and (z, y) in LESS for z in ELEMS)]
assert sorted(COVERS) == [("a", "c"), ("a", "d"), ("b", "d"), ("b", "e"), ("c", "e")]

POS = {"a": (0.0, 0.0), "b": (1.0, 0.0), "c": (-0.4, 0.9), "d": (0.3, 0.9), "e": (0.6, 1.8)}
SIDE = {"a": "below", "b": "below", "c": "left", "d": "left", "e": "above"}

ALT = ("Left: a poset with five dots. Dots a and b are at the bottom, c above a on the left, d above a and b, and e "
       "at the top, above c and b. Right: a number line from 1 to 4 with five intervals stacked above it: a from 1 to 1, b from "
       "1 to 2, c from 2 to 3, d from 3 to 4 and e from 4 to 4.")


@figure("d13-odm-intervals", size=(4.6, 2.3), aspect="equal", alt=ALT)
def intervals(c):
    for x, y in COVERS:
        c.segment(POS[x], POS[y], color="ink", width=0.8)
    for x, p in POS.items():
        c.point(p, label=x, pos=SIDE[x], r=2.4, color="ink", lcolor="ink")
    x0, unit = 2.3, 0.75
    c.segment((x0 + 0.5 * unit, -0.1), (x0 + 4.5 * unit, -0.1), color="muted", width=0.7)
    for t in range(1, 5):
        c.segment((x0 + t * unit, -0.17), (x0 + t * unit, -0.03), color="muted", width=0.7)
        c.label((x0 + t * unit, -0.17), str(t), pos="below")
    for k, x in enumerate(ELEMS):
        h = 0.25 + 0.38 * k
        p, q = (x0 + L[x] * unit, h), (x0 + R[x] * unit, h)
        if L[x] < R[x]:
            c.segment(p, q, color="accent", width=1.6)
        c.point(p, r=2.0, color="accent")
        c.point(q, r=2.0, color="accent")
        c.label((x0 + 0.5 * unit, h), x, pos="left")
