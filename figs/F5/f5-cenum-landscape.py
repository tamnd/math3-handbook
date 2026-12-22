"""F5, Chapter 8, fig:cenum-landscape. The c.e. and the co-c.e. sets as a Venn diagram.

The two ovals are the c.e. and the co-c.e. sets; they overlap in the decidable sets. The places of the sets are the
results of the chapter: thm:cenum-complement and prop:cenum-k-ce for K, K_0 and their complements, prop:cenum-tot
for E, Tot and Fin. The program checks one fact that it draws with numbers: the even numbers are decidable, as both
HaltsIfEven and its mirror list them and their complement within 40 stages for all x < 16.
"""

import math

from f5halt import HALTS_IF_EVEN, steps
from f5kit import parse

from mhb.figlib import FULL, figure, tint

HALTS_IF_ODD = parse("""
1 dec(1, 5)
2 dec(1, 4)
3 dec(2, 1)
4 halt
5 dec(2, 5)
""")
for x in range(16):
    assert (steps(HALTS_IF_EVEN, x, limit=40) is not None) == (x % 2 == 0)
    assert (steps(HALTS_IF_ODD, x, limit=40) is not None) == (x % 2 == 1)

# The lens where the ovals overlap: the arc of the left circle from -t to t, then that of the right one from
# pi - t to pi + t, where cos t = 1 / 1.95 is half the distance 2 of the centres over the radius.
T = math.acos(1.0 / 1.95)
LENS = ([(3.8 + 1.95 * math.cos(a), 2.1 + 1.95 * math.sin(a)) for a in [-T + 2 * T * k / 40 for k in range(41)]]
        + [(5.8 + 1.95 * math.cos(a), 2.1 + 1.95 * math.sin(a)) for a in [math.pi - T + 2 * T * k / 40
                                                                         for k in range(41)]])


ALT = ("A large frame marked all sets holds two overlapping ovals, c.e. on the left and co-c.e. on the right. The "
       "overlap is marked decidable and holds the empty set and the even numbers. The left part holds K and K_0; "
       "the right part holds the complements of K and K_0 and E. Outside both ovals, inside the frame, are Tot "
       "and Fin.")


@figure("f5-cenum-landscape", size=(FULL * 0.9, 2.0), alt=ALT)
def landscape(c):
    c.view(-0.2, 10.2, -0.2, 4.8)
    c.rounded_rect(0.0, 0.0, 10.0, 4.6, 0.2, color="muted", width=0.5)
    c.label((0.15, 4.45), r"\text{all sets}", pos="below right", size="scriptsize", color="muted")
    for cx in (3.8, 5.8):
        c.circle((cx, 2.1), 1.95, color=tint("accent", 0.94), width=0.1, fill=tint("accent", 0.94))
    c.polygon(LENS, fill=tint("accent", 0.82), color=tint("accent", 0.82), width=0.1)
    for cx in (3.8, 5.8):
        c.circle((cx, 2.1), 1.95, color="ink", width=0.6)
    c.label((2.6, 4.3), r"\text{c.e.}", pos="center", size="footnotesize")
    c.label((7.0, 4.3), r"\text{co-c.e.}", pos="center", size="footnotesize")
    c.label((4.8, 2.45), r"\text{decidable}", pos="center", size="scriptsize", color="accent")
    c.label((4.8, 1.8), r"\emptyset", pos="center", size="footnotesize")
    c.label((4.8, 1.2), r"\text{evens}", pos="center", size="scriptsize")
    c.label((2.7, 2.5), "K", pos="center", size="footnotesize")
    c.label((2.7, 1.7), "K_0", pos="center", size="footnotesize")
    c.label((6.9, 2.75), r"\overline{K}", pos="center", size="footnotesize")
    c.label((6.9, 2.05), r"\overline{K_0}", pos="center", size="footnotesize")
    c.label((6.9, 1.4), "E", pos="center", size="footnotesize")
    c.label((8.9, 2.5), r"\mathrm{Tot}", pos="center", size="footnotesize")
    c.label((8.9, 1.7), r"\mathrm{Fin}", pos="center", size="footnotesize")
