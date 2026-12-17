"""F6, Chapter 1, fig:cat-finite. Four small categories drawn as graphs: 1, 2, 3 and the parallel pair.

Each object is a dot. The identities are not drawn. In 3 the bent arrow from 0 to 2 is the composite of the two
arrows below it. The program builds each category from its objects and its arrows, closes the arrows under
composition, adds the identities and counts: 1, 3, 6 and 4 morphisms.
"""

from mhb.figlib import FULL, figure

from _f6 import Diagram, poset_morphisms

ONE = poset_morphisms([0], lambda x, y: x <= y)
TWO = poset_morphisms([0, 1], lambda x, y: x <= y)
THREE = poset_morphisms([0, 1, 2], lambda x, y: x <= y)
assert (len(ONE), len(TWO), len(THREE)) == (1, 3, 6)
# The parallel pair: objects 0 and 1, two arrows u and v from 0 to 1, and no composites besides the identities,
# since no arrow starts at 1 except its identity.
PAIR = [("id0", 0, 0), ("id1", 1, 1), ("u", 0, 1), ("v", 0, 1)]
composable = [(g, f) for g in PAIR for f in PAIR if f[2] == g[1]]
assert all(g[0].startswith("id") or f[0].startswith("id") for g, f in composable)
assert len(PAIR) == 4

ALT = ("Four small graphs. (a) One dot. (b) Two dots 0 and 1 with one arrow from 0 to 1. (c) Three dots 0, 1 and 2 "
       "with arrows from 0 to 1 and from 1 to 2, and a bent arrow from 0 to 2 above them. (d) Two dots 0 and 1 with "
       "two parallel arrows u and v from 0 to 1.")


@figure("f6-cat-finite", size=(FULL, 1.1), panels=4, ratios=(0.5, 1, 1.6, 1), alt=ALT)
def finite(pa, pb, pc, pd):
    a = Diagram(pa)
    a.obj("0", (0.0, 0.0), "0", dot=True)
    pa.caption = r"$\mathsf{1}$"
    b = Diagram(pb)
    b.obj("0", (0.0, 0.0), "0", dot=True)
    b.obj("1", (1.2, 0.0), "1", dot=True)
    b.arr("0", "1")
    pb.caption = r"$\mathsf{2}$"
    c = Diagram(pc)
    for k in range(3):
        c.obj(str(k), (1.2 * k, 0.0), str(k), dot=True)
    c.arr("0", "1")
    c.arr("1", "2")
    c.arr("0", "2", bend=0.25, color="accent")
    pc.caption = r"$\mathsf{3}$"
    d = Diagram(pd)
    d.obj("0", (0.0, 0.0), "0", dot=True)
    d.obj("1", (1.2, 0.0), "1", dot=True)
    d.arr("0", "1", "u", bend=0.18)
    d.arr("0", "1", "v", bend=-0.18, side="right")
    pd.caption = "parallel pair"
