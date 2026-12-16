"""G1, Chapter 1, fig:tsp-comparison. Six topologies on R ordered by fineness.

The method: the program lists the strict comparisons proved in Sections 1.1 and 1.4 (a pair (s, t) says that t is
strictly finer than s), closes the list under transitivity, checks that cocountable is incomparable with standard and
with Sorgenfrey, and draws the cover relation (the comparisons not implied by two others) as the edges of a Hasse
diagram, finer topologies higher up.
"""

import itertools

from mhb.figlib import FULL, figure

NAMES = ["indiscrete", "cofinite", "standard", "cocountable", "Sorgenfrey", "discrete"]
FINER = {("indiscrete", "cofinite"), ("cofinite", "standard"), ("cofinite", "cocountable"),
         ("standard", "Sorgenfrey"), ("Sorgenfrey", "discrete"), ("cocountable", "discrete")}
LT = set(FINER)
changed = True
while changed:
    changed = False
    for (a, b), (c, d) in itertools.product(list(LT), list(LT)):
        if b == c and (a, d) not in LT:
            LT.add((a, d))
            changed = True
assert all((a, a) not in LT for a in NAMES)
for u, v in [("cocountable", "standard"), ("cocountable", "Sorgenfrey")]:
    assert (u, v) not in LT and (v, u) not in LT
COVER = {(a, b) for (a, b) in LT if not any((a, m) in LT and (m, b) in LT for m in NAMES)}
assert COVER == FINER and len(LT) == 13

POS = {"indiscrete": (0, 0), "cofinite": (0, 1), "standard": (-1.4, 2), "cocountable": (1.4, 2.5),
       "Sorgenfrey": (-1.4, 3), "discrete": (0, 4)}

ALT = ("A diagram of six names joined by lines, finer topologies higher up. At the bottom is indiscrete, above it "
       "cofinite. From cofinite one line goes up on the left to standard and then to Sorgenfrey, and another goes up "
       "on the right to cocountable. Sorgenfrey and cocountable both join discrete at the top.")


@figure("g1-tsp-comparison", size=(FULL, 2.4), alt=ALT)
def comparison(c):
    for a, b in sorted(COVER):
        c.segment(POS[a], POS[b], color="muted", width=0.6)
    for n in NAMES:
        c.point(POS[n], color="accent")
        c.text(POS[n], n, pos="left" if POS[n][0] < 0 else "right")
