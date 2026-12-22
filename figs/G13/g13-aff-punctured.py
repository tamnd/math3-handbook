"""G13, Chapter 2, fig:aff-punctured. The plane without the origin and the two basic open sets that cover it.

The program checks on monomials that a function on both sets is a polynomial: x^i y^j lies in k[x, y]_x when j >= 0 and
in k[x, y]_y when i >= 0.
"""

from mhb.figlib import FULL, figure, tint

BOX = [(i, j) for i in range(-3, 4) for j in range(-3, 4)]
IN_X = {(i, j) for i, j in BOX if j >= 0}
IN_Y = {(i, j) for i, j in BOX if i >= 0}
assert IN_X & IN_Y == {(i, j) for i, j in BOX if i >= 0 and j >= 0}

L = 1.5
ALT = ("Three shaded squares. In the first the vertical line x = 0 is missing and drawn dashed: this is D(x), with the "
       "functions k[x, y]_x. In the second the horizontal line y = 0 is missing: this is D(y), with the functions "
       "k[x, y]_y. In the third only the origin is missing, drawn as a hollow dot: this is the union, with the functions "
       "k[x, y].")


@figure("g13-aff-punctured", size=(FULL, 2.25), panels=3, alt=ALT)
def punctured(*cs):
    for c, name, ring in zip(cs, ("D(x)", "D(y)", r"D(x) \cup D(y)"), ("k[x, y]_x", "k[x, y]_y", "k[x, y]")):
        c.polygon([(-L, -L), (L, -L), (L, L), (-L, L)], color=None, fill=tint("accent", 0.8))
        c.label((0, L), name, pos="above", size="small", gap=4)
        c.label((0, -L), ring, pos="below", size="small", gap=4)
    for c, d in ((cs[0], (0, 1)), (cs[1], (1, 0))):
        c.segment((-L * d[0], -L * d[1]), (L * d[0], L * d[1]), color="white", width=4.0)
        c.segment((-L * d[0], -L * d[1]), (L * d[0], L * d[1]), color="muted", width=0.7, dash="dashed")
    cs[0].label((0, 0.6), "x = 0", pos="right", size="footnotesize", gap=5)
    cs[1].label((0.7, 0), "y = 0", pos="above", size="footnotesize", gap=5)
    cs[2].point((0, 0), color="muted", hollow=True, r=3.0)
