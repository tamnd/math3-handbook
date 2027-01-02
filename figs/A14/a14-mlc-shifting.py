"""A14, Chapter 8, fig:mlc-shifting. The shifting lemma: a theta b, c theta d, a phi c, b phi d and b psi d give
a psi c. Checked on the group (Z/2)^2 = {0, 1, 2, 3} with XOR, whose congruence lattice is M3 and so modular: for
all congruences with theta ^ phi <= psi and all a, b, c, d, the lemma holds."""

from itertools import product

from mhb.figlib import figure

G = range(4)
SUBGROUPS = [{0}, {0, 1}, {0, 2}, {0, 3}, {0, 1, 2, 3}]
CON = [{(a, b) for a in G for b in G if a ^ b in h} for h in SUBGROUPS]

for th, ph, ps in product(CON, repeat=3):
    if not (th & ph) <= ps:
        continue
    for a, b, c, d in product(G, repeat=4):
        if (a, b) in th and (c, d) in th and (a, c) in ph and (b, d) in ph and (b, d) in ps:
            assert (a, c) in ps

ALT = ("A square with a at the top left, b at the top right, c at the bottom left and d at the bottom right. The top "
       "and bottom sides are marked theta. The left and right sides are marked phi. The right side is also marked "
       "psi, and a dashed line beside the left side is marked psi.")


@figure("a14-mlc-shifting", size=(2.4, 1.6), alt=ALT)
def shifting(c):
    a, b, cc, d = (0, 1.2), (1.6, 1.2), (0, 0), (1.6, 0)
    c.segment(a, b, color="series1", width=1.0)
    c.segment(cc, d, color="series1", width=1.0)
    c.segment(a, cc, color="series2", width=1.0)
    c.segment(b, d, color="series2", width=1.0)
    c.segment((-0.25, 1.2), (-0.25, 0), color="series3", width=1.0, dash="dashed")
    c.label((0.8, 1.2), r"\theta", pos="above")
    c.label((0.8, 0), r"\theta", pos="below")
    c.label((0, 0.6), r"\varphi", pos="right")
    c.label((1.6, 0.6), r"\varphi, \psi", pos="right")
    c.label((-0.25, 0.6), r"\psi", pos="left", color="series3")
    for q, s, pos in ((a, "a", "above left"), (b, "b", "above right"), (cc, "c", "below left"),
                      (d, "d", "below right")):
        c.point(q, label=s, pos=pos, r=1.8)
