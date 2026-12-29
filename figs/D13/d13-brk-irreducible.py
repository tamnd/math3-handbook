"""D13, Chapter 5, fig:brk-irreducible. Left: the zigzag Z with a < b, c < b, c < d. Right: its lattice of down-sets
J(Z), eight sets, drawn in two columns, {a}, {a, c}, {a, b, c} on the left, with the size as the height. The four
join-irreducible down-sets are marked. Checked: the eight points are exactly the down-sets of Z, the lines are exactly
the covers (one more element), the marked sets are exactly the sets that cover one set, they are the principal
down-sets, and no point lies closer than 0.25 units to a line that does not end at it."""

import math
from itertools import combinations

from mhb.figlib import figure

ELEMS = "abcd"
BELOW = {"a": "", "b": "ac", "c": "", "d": "c"}


def is_down(s):
    return all(y in s for x in s for y in BELOW[x])


DOWN = [frozenset(s) for k in range(5) for s in combinations(ELEMS, k) if is_down(s)]
assert len(DOWN) == 8
COVERS = [(d, e) for d in DOWN for e in DOWN if d < e and len(e) == len(d) + 1]
IRR = [e for e in DOWN if sum(1 for d, f in COVERS if f == e) == 1]
PRINCIPAL = [frozenset(x + BELOW[x]) for x in ELEMS]
assert sorted(map(sorted, IRR)) == sorted(map(sorted, PRINCIPAL))

X0 = 3.0


def ij(d):
    return len(d & {"a", "b"}), len(d & {"c", "d"})


# The sets with a and without d go on the left column, the others on the right column; the rank is the height.
def at(d):
    if not d or d == frozenset(ELEMS):
        x = X0
    else:
        x = X0 - 0.8 if "a" in d and "d" not in d else X0 + 0.8
    return (x, 0.6 * len(d))


def segdist(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


assert min(segdist(at(d), at(u), at(v)) for d in DOWN for u, v in COVERS if d not in (u, v)) > 0.25


def name(d):
    if not d:
        return r"\varnothing"
    return r"\{" + ", ".join(sorted(d)) + r"\}"


POS = {(0, 0): "below", (1, 0): "left", (0, 1): "right", (1, 1): "left", (0, 2): "right",
       (2, 1): "left", (1, 2): "right", (2, 2): "above"}
assert sorted(POS) == sorted(ij(d) for d in DOWN)

ZPT = {"a": (0.0, 0.6), "b": (0.0, 1.6), "c": (0.9, 0.6), "d": (0.9, 1.6)}

ALT = ("Left: four dots a, b, c, d in a zigzag, with lines from a up to b, from c up to b and from c up to d. Right: "
       "eight dots, the empty set at the bottom and {a, b, c, d} at the top. Between them two columns of three "
       "dots: {a}, {a, c}, {a, b, c} on the left and {c}, {c, d}, {a, c, d} on the right, joined by vertical lines "
       "and by two diagonal lines from {c} to {a, c} and from {a, c} to {a, c, d}. The dots {a}, {c}, {c, d} and {a, b, c} are coloured.")


@figure("d13-brk-irreducible", size=(4.4, 2.6), aspect="equal", alt=ALT)
def draw(c):
    for x, y in (("a", "b"), ("c", "b"), ("c", "d")):
        c.segment(ZPT[x], ZPT[y], width=0.6)
    for x, p in ZPT.items():
        c.point(p, label=x, pos="left" if x in "ab" else "right", r=2.0)
    for d, e in COVERS:
        c.segment(at(d), at(e), width=0.6, color="muted")
    for d in DOWN:
        mark = d in IRR
        c.point(at(d), label=name(d), pos=POS[ij(d)], r=2.2 if mark else 1.6, color="accent" if mark else "ink",
                lcolor="ink", size="scriptsize", halo=True)
