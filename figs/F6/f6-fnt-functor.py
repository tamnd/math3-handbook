"""F6, Chapter 2, fig:fnt-functor. A functor from the category 3 to the category 2.

The functor sends the objects 0, 1, 2 of 3 to the objects 0, 1, 1 of 2, and each arrow x → y to the arrow from the
image of x to the image of y. The arrow 1 → 2 goes to the identity of 1, drawn as a loop. The program builds both
categories as preorders, sends each arrow to the unique arrow between the images, and checks that identities go to
identities and composites to composites.
"""

from mhb.figlib import FULL, figure

from _f6 import Diagram, poset_morphisms

THREE = poset_morphisms([0, 1, 2], lambda x, y: x <= y)
TWO = poset_morphisms([0, 1], lambda x, y: x <= y)
OB = {0: 0, 1: 1, 2: 1}


def F(m):
    return (OB[m[0]], OB[m[1]])


assert all(F(m) in TWO for m in THREE)                                   # each arrow has an image
assert all(F((x, x)) == (OB[x], OB[x]) for x in OB)                      # identities go to identities
for (a, b) in THREE:
    for (c, d) in THREE:
        if b == c:
            assert F((a, d)) == (F((a, b))[0], F((c, d))[1])            # composites go to composites

ALT = ("Left: three dots 0, 1, 2 in a row with arrows 0 to 1, 1 to 2 and a bent arrow 0 to 2. Right: two dots 0 "
       "and 1 with an arrow 0 to 1 and a loop at 1. Dashed grey arrows send 0 to 0, and 1 and 2 to 1.")


@figure("f6-fnt-functor", size=(FULL, 1.5), alt=ALT)
def functor(c):
    d = Diagram(c)
    for k in range(3):
        d.obj(f"a{k}", (0.0, 1.0 - 1.0 * k), str(k), dot=True)
    d.arr("a0", "a1", "f", side="right")
    d.arr("a1", "a2", "g", side="right")
    d.arr("a0", "a2", r"g \circ f", bend=-0.3, side="left", color="accent")
    d.obj("b0", (3.0, 1.0), "0", dot=True)
    d.obj("b1", (3.0, -0.5), "1", dot=True)
    d.arr("b0", "b1", r"F(f) = F(g \circ f)", side="left", color="accent")
    d.loop("b1", r"F(g) = 1_1", angle=0.0)
    for s, t in (("a0", "b0"), ("a1", "b1"), ("a2", "b1")):
        d.arr(s, t, color="muted", dash="dashed", width=0.5)
    c.text((0.0, 1.55), "the category 3", size="footnotesize")
    c.text((3.0, 1.55), "the category 2", size="footnotesize")
