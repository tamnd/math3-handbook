"""D13, Chapter 12, fig:har-cuts. Top row: three lines a, b, c of the plane in the four positions of Section 12.1,
from case 1 (general position) to case 4 (three parallel lines). Bottom row: the intersection poset of each case, the
plane at the bottom, the three lines above it and the points of intersection at the top, with an edge for each cover.
Checked below: the points of intersection come from the equations, each case has the points of the list in Section
12.1, the sign vectors on a grid give 7, 6, 6 and 4 pieces, this equals 1 + 3 + sum (k(x) - 1), and the edges of the
bottom row are exactly the incidences of the lines and the points."""

from fractions import Fraction as Q

from mhb.figlib import figure

W, H = Q(14, 10), Q(12, 10)          # the box [0, W] x [0, H] of each top panel


def through(p, q):
    """The line u x + v y = w through the points p and q, as (u, v, w)."""
    u, v = q[1] - p[1], p[0] - q[0]
    return (u, v, u * p[0] + v * p[1])


def P(x, y):
    return (Q(x), Q(y))


CASES = [
    {"a": through(P("0", "0.35"), P("1.4", "0.35")), "b": through(P("0.15", "0.05"), P("1.05", "1.15")),
     "c": through(P("1.25", "0.05"), P("0.35", "1.15"))},
    {"a": through(P("0", "0.6"), P("1.4", "0.6")), "b": through(P("0.7", "0.6"), P("1.2", "1.15")),
     "c": through(P("0.7", "0.6"), P("0.2", "1.15"))},
    {"a": through(P("0", "0.3"), P("1.4", "0.3")), "b": through(P("0", "0.9"), P("1.4", "0.9")),
     "c": through(P("0.35", "0"), P("1.05", "1.2"))},
    {"a": through(P("0", "0.2"), P("1.4", "0.48")), "b": through(P("0", "0.55"), P("1.4", "0.83")),
     "c": through(P("0", "0.9"), P("1.4", "1.18"))},
]


def meet(l1, l2):
    u1, v1, w1 = l1
    u2, v2, w2 = l2
    det = u1 * v2 - u2 * v1
    if det == 0:
        return None
    return ((w1 * v2 - w2 * v1) / det, (u1 * w2 - u2 * w1) / det)


def points(case):
    """The points of intersection, each with the set of the lines through it."""
    out = {}
    names = sorted(case)
    for i, s in enumerate(names):
        for t in names[i + 1:]:
            m = meet(case[s], case[t])
            if m is not None:
                out.setdefault(m, set()).update({s, t})
    return {"".join(sorted(v)): k for k, v in ((k, v) for k, v in out.items())}


def at(case, p):
    return {"".join(sorted(s for s in case if case[s][0] * p[0] + case[s][1] * p[1] == case[s][2]))}


PTS = []
for case in CASES:
    pts = points(case)
    for nm, p in pts.items():
        assert at(case, p) == {nm}                      # exactly the lines of the name pass through p
        assert 0 < p[0] < W and 0 < p[1] < H
    PTS.append(pts)
assert [sorted(p) for p in PTS] == [["ab", "ac", "bc"], ["abc"], ["ac", "bc"], []]


def pieces(case, R=20.0, step=0.05):
    signs = set()
    n = int(2 * R / step)
    lines = [tuple(float(z) for z in case[s]) for s in sorted(case)]
    for i in range(n + 1):
        x = -R + i * step + 0.0123
        for j in range(n + 1):
            y = -R + j * step + 0.0071
            signs.add(tuple(u * x + v * y > w for u, v, w in lines))
    return len(signs)


for case, pts, want in zip(CASES, PTS, [7, 6, 6, 4]):
    assert pieces(case) == want == 1 + 3 + sum(len(nm) - 1 for nm in pts)


def clip(line):
    """The part of the line in the box, by the two crossings with the sides of the box."""
    u, v, w = line
    hits = set()
    for x in (Q(0), W):
        if v != 0:
            y = (w - u * x) / v
            if 0 <= y <= H:
                hits.add((x, y))
    for y in (Q(0), H):
        if u != 0:
            x = (w - v * y) / u
            if 0 <= x <= W:
                hits.add((x, y))
    hits = sorted(hits)
    assert len(hits) == 2
    return [(float(x), float(y)) for x, y in hits]


# where the name of each line goes: the end of the line in the box, and the direction of the label from it
NAMEPOS = [{"a": (1, "right"), "b": (1, "above"), "c": (0, "above")},
           {"a": (1, "right"), "b": (1, "above"), "c": (0, "above")},
           {"a": (1, "right"), "b": (1, "right"), "c": (1, "above")},
           {"a": (1, "right"), "b": (1, "right"), "c": (1, "right")}]
DX, GAP, Y0, Y1, Y2, D = 2.0, 0.45, -2.3, -1.55, -0.8, 0.14

ALT = ("Two rows of four panels. Top row: three lines a, b, c in four positions. Case 1: the line a is horizontal and "
       "b and c cross it and each other, three points of intersection. Case 2: the three lines pass through one point. "
       "Case 3: a and b are horizontal and parallel, and c crosses both. Case 4: three parallel lines. Bottom row: "
       "for each case the plane R^2 at the bottom, the lines a, b, c above it, each joined to the plane, and at the "
       "top the points of intersection, each joined to the lines through it: ab, ac, bc in case 1; abc in case 2, "
       "joined to all three lines; ac and bc in case 3; no points in case 4.")


@figure("d13-har-cuts", size=(5.3, 3.1), aspect="equal", alt=ALT)
def cuts(c):
    for k, (case, pts) in enumerate(zip(CASES, PTS)):
        ox = k * DX
        for s in sorted(case):
            ends = clip(case[s])
            ends = [(ox + x, y) for x, y in ends]
            c.segment(ends[0], ends[1], color="accent", width=1.1)
            i, pos = NAMEPOS[k][s]
            c.label(ends[i], s, pos=pos, gap=2.0)
        for nm, p in pts.items():
            c.point((ox + float(p[0]), float(p[1])), r=1.3)
        cx = ox + 0.7
        c.label((cx, -2.75), "\\text{case } %d" % (k + 1), pos="center", size="footnotesize")
        at = {"R": (cx, Y0)}
        for i, s in enumerate("abc"):
            at[s] = (cx + (i - 1) * GAP, Y1)
        names = sorted(pts)
        for i, nm in enumerate(names):
            at[nm] = (cx + (i - (len(names) - 1) / 2) * GAP, Y2)
        for s in "abc":
            c.segment((at["R"][0], at["R"][1] + D), (at[s][0], at[s][1] - D), color="muted", width=0.5)
            for nm in names:
                if s in nm:
                    c.segment((at[s][0], at[s][1] + D), (at[nm][0], at[nm][1] - D), color="muted", width=0.5)
        c.label(at["R"], "\\mathbb{R}^2", pos="center", size="footnotesize")
        for s in "abc":
            c.label(at[s], s, pos="center", size="footnotesize")
        for nm in names:
            c.label(at[nm], nm, pos="center", size="footnotesize")
