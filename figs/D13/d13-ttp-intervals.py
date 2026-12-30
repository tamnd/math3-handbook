"""D13, Chapter 11, fig:ttp-intervals. The eight subsets of the edges a < b < c of a triangle (the matroid U_{2,3}),
split into the intervals [B - In(B), B + Ex(B)] of the three bases. Checked below: for each base, In(B) and Ex(B) by
the least element of the fundamental cocircuit and circuit; the three intervals are disjoint and cover all eight
subsets, and the terms x^|In| y^|Ex| are x^2, x and y, whose sum is T(U_{2,3}) = x^2 + x + y."""

from itertools import combinations

from mhb.figlib import figure

E = "abc"


def rank(A):
    return min(len(A), 2)


def closure_circuit(B, f):
    """The fundamental circuit of f outside B in U_{2,3}: f and the elements e of B with B - e + f a base."""
    return sorted([f] + [e for e in B if rank(set(B) - {e} | {f}) == 2])


def cocircuit(B, e):
    return sorted([e] + [f for f in E if f not in B and e in closure_circuit(B, f)])


BASES = ["".join(A) for A in combinations(E, 2)]
INTERVALS = {}
for B in BASES:
    ins = [e for e in B if min(cocircuit(B, e)) == e]
    exs = [f for f in E if f not in B and min(closure_circuit(B, f)) == f]
    low, high = set(B) - set(ins), set(B) | set(exs)
    members = ["".join(sorted(S)) for k in range(4) for S in combinations(E, k) if low <= set(S) <= high]
    INTERVALS[B] = (ins, exs, members)
assert {B: (i, x) for B, (i, x, m) in INTERVALS.items()} == {"ab": (["a", "b"], []), "ac": (["a"], []),
                                                             "bc": ([], ["a"])}
assert sorted(m for _, _, ms in INTERVALS.values() for m in ms) == sorted(
    "".join(S) for k in range(4) for S in combinations(E, k))
TERM = {"ab": "x^2", "ac": "x", "bc": "y"}

POS = {"": (1.0, 0.0), "a": (0.0, 1.0), "b": (1.0, 1.0), "c": (2.0, 1.0), "ab": (0.0, 2.0), "bc": (1.0, 2.0),
       "ac": (2.0, 2.0), "abc": (1.0, 3.0)}
TERMPOS = {"ab": (-0.8, 1.0), "ac": (2.5, 1.5), "bc": (1.5, 3.0)}
NAME = {"": r"\emptyset"}


def covers():
    keys = list(POS)
    return [(s, t) for s in keys for t in keys if len(t) == len(s) + 1 and set(s) <= set(t)]


def hull(points, pad):
    cx = sum(p[0] for p in points) / len(points)
    cy = sum(p[1] for p in points) / len(points)
    if len(points) == 2:
        (x0, y0), (x1, y1) = points
        ln = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        ux, uy = (x1 - x0) / ln, (y1 - y0) / ln
        nx, ny = -uy, ux
        a0, a1 = (x0 - pad * ux, y0 - pad * uy), (x1 + pad * ux, y1 + pad * uy)
        return [(a0[0] + pad * nx, a0[1] + pad * ny), (a1[0] + pad * nx, a1[1] + pad * ny),
                (a1[0] - pad * nx, a1[1] - pad * ny), (a0[0] - pad * nx, a0[1] - pad * ny)]
    out = []
    for x, y in points:
        dx, dy = x - cx, y - cy
        ln = (dx * dx + dy * dy) ** 0.5
        out.append((x + pad * 1.6 * dx / ln, y + pad * 1.6 * dy / ln))
    return out


ALT = ("The eight subsets of the edges a, b, c of a triangle in four rows: the empty set at the bottom; a, b, c; "
       "ab, bc, ac; and abc at the top, with lines between sets that differ in one edge. "
       "Three shaded regions split them: "
       "the empty set, a, b and ab, with the term x^2; c and ac, with the term x; and bc and abc, with the term y.")


@figure("d13-ttp-intervals", size=(3.2, 2.6), aspect="equal", alt=ALT)
def intervals(c):
    inside = set()
    for B, (ins, exs, members) in INTERVALS.items():
        order = sorted(members, key=lambda m: (len(m), m))
        pts = [POS[m] for m in order]
        if len(pts) == 4:
            pts = [POS[""], POS["b"], POS["ab"], POS["a"]]
        c.region(hull(pts, 0.28), color="accent", edge="accent", width=0.6)
        for s, t in covers():
            if s in members and t in members:
                inside.add((s, t))
        c.label(TERMPOS[B], TERM[B], pos="center", size="small", color="accent")
    for s, t in covers():
        c.segment(POS[s], POS[t], color="ink" if (s, t) in inside else "muted", width=1.2 if (s, t) in inside else 0.5)
    for m, p in POS.items():
        c.label(p, NAME.get(m, m), pos="center", size="small", halo=True)
