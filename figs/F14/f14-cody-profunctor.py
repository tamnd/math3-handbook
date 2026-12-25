"""F14, Chapter 8, fig:cody-profunctor. Two ways through the middle category that the composite identifies.

As a check, the program glues the pairs of an example with a morphism g from b to b', and finds one class.
"""

from mhb.figlib import FULL, figure, tint

from _f14 import Diagram

# Q(c, b) = {q}, Q(c, b') = {gq}, P(b', a) = {p}, P(b, a) = {pg}: the pairs at b and at b', and the rule of the coend
PAIRS = {("q", "pg"), ("gq", "p")}
RULE = {(("gq", "p"), ("q", "pg"))}
assert {x for pair in RULE for x in pair} == PAIRS and len(PAIRS) - len(RULE) == 1

ALT = ("Three boxes side by side for the categories C, B and A. The left box holds the object c, the middle box holds "
       "b above b', and the right box holds a. In the middle box the arrow g goes down from b to b'. The upper way "
       "from c to a goes by q to b and by pg to a. The lower way goes by gq to b' and by p to a.")


@figure("f14-cody-profunctor", size=(FULL, 2.1), alt=ALT)
def profunctor(c):
    d = Diagram(c)
    for x, name in ((0, "C"), (3.2, "B"), (6.4, "A")):
        c.rounded_rect(x - 0.6, -1.35, x + 0.6, 1.35, 0.2, color=None, fill=tint("accent"))
        c.label((x, 1.4), rf"\mathcal{{{name}}}", pos="above", size="small", color="muted")
    d.obj("c", (0, 0))
    d.obj("b", (3.2, 0.9))
    d.obj("b'", (3.2, -0.9))
    d.obj("a", (6.4, 0))
    d.arr("c", "b", "q", color="accent")
    d.arr("b'", "a", "p", side="right", color="accent")
    d.arr("b", "b'", "g", side="left")
    d.arr("c", "b'", "g q", side="right")
    d.arr("b", "a", "p g")
