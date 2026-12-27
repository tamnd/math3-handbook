"""F14, Chapter 12, fig:dlgn-partitions. The composite of two partition diagrams with one lost component.

The program computes the composite: it joins the blocks that share a middle point, and it counts the components that
have no outer point. It checks that the result is the diagram on the right and that one component is lost.
"""

from mhb.figlib import FULL, figure

from _strings14 import down, strand, turn

# points: ("u", i) above, ("m", i) in the middle, ("l", i) below
PI = [[("u", 1), ("u", 2), ("m", 1)], [("u", 3), ("m", 2)], [("m", 3), ("m", 4)]]
SIGMA = [[("m", 1), ("m", 2), ("l", 1)], [("m", 3), ("m", 4)], [("l", 2)]]
RESULT = [[("u", 1), ("u", 2), ("u", 3), ("l", 1)], [("l", 2)]]


def compose(a, b):
    parts = [set(x) for x in a]
    for block in b:
        hit = [p for p in parts if p & set(block)]
        parts = [p for p in parts if not p & set(block)] + [set(block).union(*hit)]
    outer = [sorted(x for x in p if x[0] != "m") for p in parts]
    return sorted((x for x in outer if x), key=len, reverse=True), sum(not x for x in outer)


OUT, LOST = compose(PI, SIGMA)
assert LOST == 1 and sorted(map(set, OUT), key=len) == sorted(map(set, RESULT), key=len)

ALT = ("Left: two diagrams, one above the other, with 3 points above, 4 points in the middle and 2 points below. In the upper "
       "diagram the points 1 and 2 are joined to the middle point 1, the point 3 to the middle point 2, and the middle points 3 "
       "and 4 to each other. In the lower diagram the middle points 1 and 2 are joined to the lower point 1, the middle points "
       "3 and 4 to each other, and the lower point 2 is free. The middle points 3 and 4 form a closed dashed loop. Right: the "
       "letter t times the diagram in which all three upper points are joined to the lower point 1 and the lower point 2 is free.")


@figure("f14-dlgn-partitions", size=(FULL, 2.3), alt=ALT)
def draw(a):
    D, H = 0.8, 1.15

    def at(p, x0, high, low):
        n = {"u": 3, "m": 4, "l": 2}[p[0]]
        y = {"u": high, "m": (high + low) / 2, "l": low}[p[0]]
        return (x0 + (p[1] - 1 + (4 - n) / 2) * D, y)

    def P(k, i):
        return at((k, i), 0.0, H, -H)

    # the stack
    for p, q in ((("u", 1), ("m", 1)), (("u", 3), ("m", 2)), (("m", 1), ("l", 1)), (("m", 2), ("l", 1))):
        strand(a, down([P(*p), P(*q)]))
    strand(a, turn(P("u", 1)[0], P("u", 2)[0], H, -0.3))
    for s in (0.42, -0.42):
        strand(a, turn(P("m", 3)[0], P("m", 4)[0], 0, s), color="accent", dash="dashed")
    a.segment((-0.45, 0), (3 * D + 0.45, 0), color="muted", width=0.5, dash="dotted")
    for k, n in (("u", 3), ("m", 4), ("l", 2)):
        for i in range(1, n + 1):
            a.point(P(k, i), size=3)
    a.label((-0.55, H / 2), r"\pi", pos="left", size="small")
    a.label((-0.55, -H / 2), r"\sigma", pos="left", size="small")
    a.label((3 * D + 1.1, 0), r"= \ \ t \ \cdot", pos="center", size="small")

    # the result
    X, h = 3 * D + 1.9, 0.62

    def Q(k, i):
        return at((k, i), X, h, -h)

    strand(a, turn(Q("u", 1)[0], Q("u", 2)[0], h, -0.26))
    strand(a, turn(Q("u", 2)[0], Q("u", 3)[0], h, -0.26))
    strand(a, down([Q("u", 1), Q("l", 1)]))
    for k, n in (("u", 3), ("l", 2)):
        for i in range(1, n + 1):
            a.point(Q(k, i), size=3)
    a.label((X + 3 * D - 0.15, 0), r"\sigma \cdot \pi", pos="right", size="small")
