"""F13, Chapter 10, fig:soar-ideals. A Turing ideal as a region among all sets of numbers.

The picture is a finite model: a set is a point (a, b), one set is computable from another one if both coordinates are
at most as large, and the join takes the larger coordinates. The point (a, b) is drawn at the height a + b.
"""

from mhb.figlib import FULL, figure, tint

POINTS = {"Z": (1, 0), "X": (2, 1), "Y": (1, 2)}


def below(p, q):
    return p[0] <= q[0] and p[1] <= q[1]


def join(p, q):
    return max(p[0], q[0]), max(p[1], q[1])


POINTS["J"] = join(POINTS["X"], POINTS["Y"])
CHAIN = [(k, k) for k in (2, 3, 4)]
OUT = (5, 1)   # a set outside: the region has only points with first coordinate at most 4.5
IDEAL = [(a, b) for a in range(5) for b in range(5)]
assert POINTS["J"] == (2, 2) == CHAIN[0]
assert below(POINTS["Z"], POINTS["X"]) and not below(POINTS["X"], POINTS["Y"]) and not below(POINTS["Y"], POINTS["X"])
assert all(q in IDEAL for p in IDEAL for q in [(a, b) for a in range(p[0] + 1) for b in range(p[1] + 1)])   # closed downwards
assert all(join(p, q) in IDEAL for p in IDEAL for q in IDEAL) and OUT not in IDEAL                          # closed under join

HI = 3.1
ALT = ("A large region that opens upward has the name all sets of numbers. Inside it a smaller shaded region has "
       "the name ideal. Both start at the bottom in a small dark box with the words computable sets. In the "
       "shaded region X and Y stand at the same height. Lines go from X and from Y up to their join. A line goes "
       "from X down to Z, which is computable from X. Above the join more points follow, with dots, up to the "
       "upper border of the shaded region, which is dashed. One more point lies outside the shaded region, to "
       "the right.")


@figure("f13-soar-ideals", size=(FULL, HI), alt=ALT)
def ideals(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    ox, oy, ux, uy = W / 2, 0.75, 1.15, 0.62

    def at(p):
        return ox + ux * (p[0] - p[1]), oy + uy * (p[0] + p[1])

    big, end = 5.25, 4.6
    c.polygon([at((-0.35, -0.35)), at((big, -0.35)), (at((big, 0))[0], H - 0.1), (at((0, big))[0], H - 0.1), at((-0.35, big))], color="muted",
              width=0.6, fill="white", layer=0)
    c.path([at(p) for p in ((-0.2, -0.2), (end, -0.2), (end, end), (-0.2, end))], color=tint("accent", 0.85), width=0.1, closed=True,
           fill=tint("accent", 0.85), layer=1)
    c.polyline([at((-0.2, end)), at((-0.2, -0.2)), at((end, -0.2))], color="accent", width=1.0)
    c.polyline([at((end, -0.2)), at((end, end)), at((-0.2, end))], color="accent", width=1.0, dash="dashed")
    J, X, Y, Z = (at(POINTS[k]) for k in "JXYZ")
    for p, q in ((X, J), (Y, J), (Z, X)):
        c.segment(p, q, width=0.8)
    for p in CHAIN[1:]:
        q = at((p[0] - 1, p[1] - 1))
        c.segment(q, at(p), width=0.8, dash="dotted")
        c.point(at(p))
    c.rounded_rect(ox - 1.35, oy - 0.62, ox + 1.35, oy - 0.02, 0.1, color="ink", width=0.7, fill=tint("accent", 0.6))
    c.text((ox, oy - 0.32), "computable sets", size="footnotesize")
    for p, name, pos in ((X, "X", "right"), (Y, "Y", "left"), (Z, "Z", "left")):
        c.point(p, name, pos=pos)
    c.point(J)
    c.label((J[0] + 0.12, J[1] + 0.27), r"X \oplus Y", pos="right", size="small", gap=0)
    c.point(at(OUT), color="muted")
    c.text((at(OUT)[0], at(OUT)[1] + 0.36), "not in the ideal", pos="center", size="footnotesize", color="muted")
    c.text((at((1.0, 4.4))[0], at((0.9, 3.6))[1]), "ideal", size="small", color="accent")
    c.text((0.65, H - 0.4), "all sets of numbers", pos="right", size="small", color="muted", gap=0)
