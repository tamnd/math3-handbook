"""A14, Chapter 1, fig:ltc-fixed-points. The lattice L = {0, a, b, d, 1} and the map f of eq:ltc-five-map. Checked: f
preserves the order, its fixed points are 0, a, b and 1, the join of a and b is d in L and 1 in the fixed points."""

import math

from mhb.figlib import figure

L = ["0", "a", "b", "d", "1"]
LESS = {("0", "a"), ("0", "b"), ("0", "d"), ("0", "1"), ("a", "d"), ("b", "d"), ("a", "1"), ("b", "1"), ("d", "1")}


def le(x, y):
    return x == y or (x, y) in LESS


F = {"0": "0", "a": "a", "b": "b", "d": "1", "1": "1"}
assert all(le(F[x], F[y]) for x in L for y in L if le(x, y))
FIX = [x for x in L if F[x] == x]
assert FIX == ["0", "a", "b", "1"]


def join(x, y, within):
    ups = [z for z in within if le(x, z) and le(y, z)]
    (least,) = [z for z in ups if all(le(z, w) for w in ups)]
    return least


assert join("a", "b", L) == "d" and join("a", "b", FIX) == "1"
COVERS = [("0", "a"), ("0", "b"), ("a", "d"), ("b", "d"), ("d", "1")]
AT = {"0": (0, 0), "a": (-0.8, 1), "b": (0.8, 1), "d": (0, 2), "1": (0, 3)}

ALT = ("A Hasse diagram with 0 at the bottom, a and b side by side above it, d above both, and 1 at the top. The "
       "dots of 0, a, b and 1, the fixed points of f, are in color, and d is black. A curved arrow labeled f goes "
       "from d to 1 at the right of the line between them.")


@figure("a14-ltc-fixed-points", size=(2.2, 2.2), alt=ALT)
def fixed_points(c):
    for x, y in COVERS:
        c.segment(AT[x], AT[y], color="ink", width=0.6)
    for x, p in AT.items():
        c.point(p, label=x, pos="left" if x in ("a", "0", "d", "1") else "right", r=2.2,
                color="accent" if x in FIX else "ink", lcolor="ink", halo=True)
    arc = [(0.15 + 0.4 * math.sin(math.pi * t), 2.12 + 0.76 * t) for t in (i / 20 for i in range(21))]
    c.path(arc, color="accent", width=0.9, arrow="->", smooth=True)
    c.label((0.55, 2.5), "f", pos="right", color="accent")
