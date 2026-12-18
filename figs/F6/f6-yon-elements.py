"""F6, Chapter 4, fig:yon-elements. The action groupoid of S_3 acting on three points.

The presheaf F on B S_3 is the right action x · g = g^{-1}(x) on {1, 2, 3}. Left: the action of s = (1 2) (ink) and
t = (1 2 3) (accent), as maps x ↦ x · g. Right: the category of elements; a morphism g: y → x means x · g = y, so g
gives an arrow from g^{-1}(x) to x. The program builds the category of elements, and finds 18 morphisms, each
invertible, two morphisms between each pair of objects, and no terminal object. For S_3 acting on itself by
h · g = h g it finds 36 morphisms and six terminal objects.
"""

from itertools import permutations

from mhb.figlib import FULL, figure

from _f6 import Diagram, Perm

G = [Perm(p) for p in permutations((1, 2, 3))]
e, s, t = Perm.identity(3), Perm((2, 1, 3)), Perm((2, 3, 1))


def elements(points, act):
    """The morphisms (g, y, x) with x · g = y, composed as in B S_3: (h: z → y) then (g: y → x) is g h."""
    mors = [(g, act(x, g), x) for x in points for g in G]
    for g, y, x in mors:                                   # composites stay in the category
        for h, z, y2 in mors:
            if y2 == y:
                assert (g * h, z, x) in mors
    return mors


def check(points, act):
    for x in points:
        for g in G:
            for h in G:
                assert act(act(x, g), h) == act(x, g * h)    # a right action: (x · g) · h = x · (g h)
    mors = elements(points, act)
    for g, y, x in mors:                                    # each morphism has an inverse
        assert (g.inv(), x, y) in mors
    terminal = [x for x in points if all(sum(1 for g, y2, x2 in mors if y2 == y and x2 == x) == 1 for y in points)]
    return mors, terminal


def on_points(x, g):
    return g.inv()[x - 1]


mors, terminal = check((1, 2, 3), on_points)
assert len(mors) == 18 and terminal == []
assert all(sum(1 for g, y2, x2 in mors if (y2, x2) == (y, x)) == 2 for y in (1, 2, 3) for x in (1, 2, 3))
mors6, terminal6 = check(G, lambda h, g: h * g)
assert len(mors6) == 36 and len(terminal6) == 6
assert [on_points(x, s) for x in (1, 2, 3)] == [2, 1, 3] and [on_points(x, t) for x in (1, 2, 3)] == [3, 1, 2]

ALT = ("Two triangles of three dots 1, 2, 3. Left: the action; ink arrows swap 1 and 2 with a loop at 3, and accent "
       "arrows go 1 to 3, 3 to 2 and 2 to 1. Right: the category of elements; ink arrows swap 1 and 2 with a loop at 3, "
       "and accent arrows go 1 to 2, 2 to 3 and 3 to 1.")

AT = {1: (0.0, 0.0), 2: (1.6, 0.0), 3: (0.8, 1.3)}


def draw(c, arrow):
    d = Diagram(c)
    for x, p in AT.items():
        d.obj(str(x), p, str(x) if x != 3 else "", dot=True)
    c.label(AT[3], "3", pos=180.0, size="small")              # beside the dot, clear of the arrows below it
    for g, col in ((s, "ink"), (t, "accent")):
        for x in (1, 2, 3):
            src, dst = arrow(x, g)
            if src == dst:
                d.loop(str(src), angle=90.0, r=0.16, color=col)
            else:
                bend = 0.18 if g == s else -0.2
                if g == t and {src, dst} == {1, 2}:       # below the two ink arcs between 1 and 2
                    bend = -0.5 if src == 1 else 0.5
                d.arr(str(src), str(dst), bend=bend, color=col)


@figure("f6-yon-elements", size=(FULL, 2.0), panels=2, alt=ALT)
def elements_fig(a, b):
    draw(a, lambda x, g: (x, on_points(x, g)))
    a.caption = r"$x \mapsto x \cdot g$ on $\{1, 2, 3\}$"
    draw(b, lambda x, g: (on_points(x, g), x))
    b.caption = r"$\operatorname{el}(F)$: $g \colon x \cdot g \to x$"
