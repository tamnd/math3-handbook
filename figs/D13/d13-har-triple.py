"""D13, Chapter 12, fig:har-triple. The triple (A, A', A'') at the line c for the three lines a, b, c of case 1 of
Section 12.1. Left: A = {a, b, c}. Middle: the deletion A' = {a, b}. Right: the restriction A'', the two points a n c
and b n c on the line c. Checked below: the three lines are in general position (no two parallel, no common point),
the two points lie on c and are distinct, and chi(A) = chi(A') - chi(A'') holds for the counts of Section 12.4:
t^2 - 3t + 3 = (t - 1)^2 - (t - 2)."""

from fractions import Fraction as Q

from mhb.figlib import figure

W, H = Q(14, 10), Q(12, 10)


def through(p, q):
    u, v = q[1] - p[1], p[0] - q[0]
    return (u, v, u * p[0] + v * p[1])


def P(x, y):
    return (Q(x), Q(y))


L = {"a": through(P("0", "0.35"), P("1.4", "0.35")), "b": through(P("0.15", "0.05"), P("1.05", "1.15")),
     "c": through(P("1.25", "0.05"), P("0.35", "1.15"))}


def meet(l1, l2):
    u1, v1, w1 = l1
    u2, v2, w2 = l2
    det = u1 * v2 - u2 * v1
    if det == 0:
        return None
    return ((w1 * v2 - w2 * v1) / det, (u1 * w2 - u2 * w1) / det)


def on(line, p):
    return line[0] * p[0] + line[1] * p[1] == line[2]


AB, AC, BC = meet(L["a"], L["b"]), meet(L["a"], L["c"]), meet(L["b"], L["c"])
assert None not in (AB, AC, BC) and len({AB, AC, BC}) == 3
assert on(L["c"], AC) and on(L["c"], BC) and not on(L["c"], AB)


def poly(coeffs, t):
    return sum(k * t ** i for i, k in enumerate(reversed(coeffs)))


for t in range(-3, 6):
    assert poly([1, -3, 3], t) == (t - 1) ** 2 - (t - 2)


def clip(line):
    u, v, w = line
    hits = set()
    for x in (Q(0), W):
        if v != 0 and 0 <= (w - u * x) / v <= H:
            hits.add((x, (w - u * x) / v))
    for y in (Q(0), H):
        if u != 0 and 0 <= (w - v * y) / u <= W:
            hits.add(((w - v * y) / u, y))
    hits = sorted(hits)
    assert len(hits) == 2
    return [(float(x), float(y)) for x, y in hits]


NAMEPOS = {"a": (1, "right"), "b": (1, "above"), "c": (0, "above")}
DX = 2.05

ALT = ("Three panels. Left: three lines a, b, c in general position; a is horizontal, b rises to the right, c rises "
       "to the left, and they meet in three points. Middle: only the lines a and b, with their point of intersection. "
       "Right: only the line c, with the two points where a and b crossed it, named a cap c and b cap c.")


@figure("d13-har-triple", size=(5.3, 1.75), aspect="equal", alt=ALT)
def triple(c):
    for k, (names, title) in enumerate([("abc", "\\mathcal{A}"), ("ab", "\\mathcal{A}'"), ("c", "\\mathcal{A}''")]):
        ox = k * DX
        for s in names:
            e0, e1 = [(ox + x, y) for x, y in clip(L[s])]
            c.segment(e0, e1, color="accent" if k < 2 or s != "c" else "ink", width=1.1)
            i, pos = NAMEPOS[s]
            c.label((e0, e1)[i], s, pos=pos, gap=2.0)
        if k == 0:
            for p in (AB, AC, BC):
                c.point((ox + float(p[0]), float(p[1])), r=1.3)
        if k == 1:
            c.point((ox + float(AB[0]), float(AB[1])), r=1.3)
        if k == 2:
            c.point((ox + float(AC[0]), float(AC[1])), label="a \\cap c", pos="above right", r=1.6)
            c.point((ox + float(BC[0]), float(BC[1])), label="b \\cap c", pos="above right", r=1.6)
        c.label((ox + 0.7, -0.22), title, pos="center")
