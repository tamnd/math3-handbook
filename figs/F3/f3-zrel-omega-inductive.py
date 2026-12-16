"""F3, Chapter 2, fig:zrel-omega-inductive. Three inductive sets I1, I2, I3, each with the chain 0, 1, 2, ... and
other elements, and their common part, which holds the chain and nothing else. The set omega is the common part of
all inductive sets.

The program models each inductive set as the chain 0..5 plus extra points, and checks that the intersection of the
three is the chain.
"""

from mhb.figlib import FULL, figure, tint

CHAIN = {(x, 0.0) for x in range(6)}
I1 = CHAIN | {(1.0, 1.0), (3.5, 1.1), (5.0, 0.9)}
I2 = CHAIN | {(0.5, -1.0), (2.5, -1.1), (4.5, -0.9)}
I3 = CHAIN | {(7.0, 0.4), (7.6, -0.3)}
assert I1 & I2 & I3 == CHAIN

ALT = ("Six dots 0 to 5 in a row, followed by three small dots for the rest of the chain. Three outlined regions "
       "contain the row: I1 extends upward with three extra dots, I2 extends downward with three extra dots, and I3 "
       "extends to the right with two extra dots. The thin strip around the row, where all three regions overlap, is "
       "shaded in the accent colour and labelled omega.")


@figure("f3-zrel-omega-inductive", size=(FULL * 0.9, 1.9), alt=ALT)
def omega_inductive(c):
    c.rounded_rect(-0.5, -0.38, 6.6, 0.42, 0.2, color=None, fill=tint("accent", 0.75))
    c.rounded_rect(-0.6, -0.48, 6.7, 1.55, 0.3, color="ink", width=0.6)
    c.rounded_rect(-0.7, -1.55, 6.8, 0.52, 0.3, color="ink", width=0.6, dash="dashed")
    c.rounded_rect(-0.8, -0.58, 8.2, 0.62, 0.3, color="muted", width=0.6, dash="dotted")
    c.label((-0.6, 1.55), "I_1", pos="above right")
    c.label((-0.7, -1.55), "I_2", pos="below right")
    c.label((8.2, 0.62), "I_3", pos="above left", color="muted")
    c.label((6.25, 0.0), r"\omega", pos="center", color="accent")
    for (x, y) in sorted(CHAIN):
        c.point((x, y), str(int(x)), pos="above", color="accent")
    for x in (5.45, 5.6, 5.75):
        c.point((x, 0.0), r=0.7, color="accent")
    for (x, y) in sorted((I1 | I2 | I3) - CHAIN):
        c.point((x, y), color="muted")
