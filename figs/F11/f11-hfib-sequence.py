"""F11, Chapter 9, fig:hfib-sequence. The fiber sequence of a pointed map f : E -> B.

One row of six places, from left to right: dots, Omega E, Omega B, F, E, B. The arrows between them carry the
maps of the text: inv o Omega(f) from Omega E to Omega B, delta from Omega B to F, i from F to E, and f from E to B.
Three braces mark the three triples X -> Y -> Z of the text in which X is the fiber of Y -> Z: (F, E, B) and
(Omega E, Omega B, F) below the row, and (Omega B, F, E) above it. The two braces below share the place F, so
they are at two depths. The program checks that each arrow has room between its names and that braces on one
side that share a place are at different depths.
"""

import numpy as np

from mhb.figlib import figure

W, H = 5.3, 1.3
NAMES = [r"\cdots", r"\Omega E", r"\Omega B", "F", "E", "B"]
XS = [0.25, 1.15, 2.35, 3.35, 4.2, 5.0]
Y = 0.68
MAPS = [None, r"\mathrm{inv} \circ \Omega(f)", r"\delta", "i", "f"]      # the map from place k to place k + 1
HALF = [0.12, 0.25, 0.25, 0.12, 0.12, 0.12]                              # half widths of the names
TRIPLES = [(3, "below", 0.18), (2, "above", 0.4), (1, "below", 0.42)]     # the first place, the side, the gap
for k in range(len(XS) - 1):
    assert XS[k] + HALF[k] + 0.12 < XS[k + 1] - HALF[k + 1]              # room for each arrow
for k, s, g in TRIPLES:                                                  # braces on one side that share a place
    for k2, s2, g2 in TRIPLES:                                           # are at different depths
        if k < k2 and s == s2 and k2 <= k + 2:
            assert abs(g - g2) > 0.15

ALT = ("A row: dots, Omega E, Omega B, F, E, B, with arrows from each to the next. The arrows are labeled inv after "
       "Omega(f), delta, i and f. Braces group F, E, B below the row, Omega B, F, E above it, and Omega E, "
       "Omega B, F below it.")


@figure("f11-hfib-sequence", size=(W, H), alt=ALT)
def sequence(c):
    c.view(0, W, 0, H)
    for k, name in enumerate(NAMES):
        c.label((XS[k], Y), name, pos="center")
    for k in range(len(XS) - 1):
        p, q = np.array([XS[k] + HALF[k] + 0.04, Y]), np.array([XS[k + 1] - HALF[k + 1] - 0.04, Y])
        c.arrow(p, q, width=0.6)
        if MAPS[k]:
            c.label((p + q) / 2, MAPS[k], pos="above", size="footnotesize", gap=2.5)
    for k, side, g in TRIPLES:
        a, b = XS[k] - HALF[k], XS[k + 2] + HALF[k + 2]
        if side == "below":
            c.brace((b - 0.02, Y - g), (a + 0.02, Y - g), color="muted")
        else:
            c.brace((a + 0.02, Y + g), (b - 0.02, Y + g), color="muted")
