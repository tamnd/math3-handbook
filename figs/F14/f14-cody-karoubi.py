"""F14, Chapter 8, fig:cody-karoubi. The Karoubi envelope of the monoid with the elements 1 and e, where ee = e.

The program computes the objects and the morphisms of the envelope.
"""

from mhb.figlib import FULL, figure

from _f14 import Diagram

M = "1e"


def mul(x, y):
    return "e" if "e" in (x, y) else "1"


OBJECTS = [d for d in M if mul(d, d) == d]
HOM = {(d, e): [f for f in M if mul(mul(e, f), d) == f] for d in OBJECTS for e in OBJECTS}
assert HOM == {("1", "1"): ["1", "e"], ("1", "e"): ["e"], ("e", "1"): ["e"], ("e", "e"): ["e"]}

ALT = ("Left: one object, a star, with two loops, 1 above and e below. Right: two objects (star, 1) and (star, e). The "
       "object (star, 1) has a loop 1 above and a loop e = sr below. A bent arrow r goes from (star, 1) to (star, e), "
       "and a bent arrow s goes back. The object (star, e) has one loop, its identity e = rs. An arrow J points from "
       "the left picture to the right one.")


@figure("f14-cody-karoubi", size=(FULL, 1.9), alt=ALT)
def karoubi(c):
    d = Diagram(c)
    d.obj("x", (0, 0), r"\ast")
    d.loop("x", "1", 90)
    d.loop("x", "e", -90)
    c.arrow((1.1, 0), (2.3, 0), color="muted")
    c.label((1.7, 0), "J", pos="above", size="footnotesize", color="muted")
    d.obj("one", (3.6, 0), r"(\ast, 1)")
    d.obj("e", (6.6, 0), r"(\ast, e)", color="accent")
    d.loop("one", "1", 90)
    d.loop("one", "e = s r", -90)
    d.arr("one", "e", "r", bend=0.22, color="accent")
    d.arr("e", "one", "s", bend=0.22, color="accent")
    d.loop("e", "e = r s", 90, color="accent")
