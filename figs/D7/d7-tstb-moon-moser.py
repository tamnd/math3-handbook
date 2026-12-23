"""D7, Chapter 1, fig:tstb-moon-moser. A triangle A and a vertex w outside it, in the three cases of the double count
for s = 3.

For each case the program counts the sides of A that form a triangle with w: three if w is adjacent to all of A, one
if one edge is missing, none if two are missing.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from tstbkit import R  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

POS = {1: (-0.8, 0.0), 2: (0.0, -0.55), 3: (0.8, 0.0)}
W = (0.0, 1.05)
CASES = [({1, 2, 3}, 3), ({2, 3}, 1), ({3}, 0)]
FACES = [[f for f in combinations((1, 2, 3), 2) if set(f) <= nb] for nb, _ in CASES]
assert [len(f) for f in FACES] == [k for _, k in CASES]

ALT = ("Three copies of a triangle with a vertex w above it. In the first w is joined to all three corners. In the "
       "second one line from w is dashed, and the triangle of w with the side between the second and the third corner "
       "is shaded. In the third two lines from w are dashed.")


@figure("d7-tstb-moon-moser", size=(FULL, 1.8), panels=3, alt=ALT)
def moon_moser(*cs):
    for k, c in enumerate(cs):
        nb = CASES[k][0]
        if len(FACES[k]) == 1:
            c.region([W] + [POS[i] for i in FACES[k][0]], color="accent", k=0.8)
        for f in combinations((1, 2, 3), 2):
            on = f in FACES[k]
            c.segment(POS[f[0]], POS[f[1]], color="accent" if on else "ink", width=1.8 if on else style.VECTOR)
        for i in (1, 2, 3):
            c.segment(W, POS[i], color="ink" if i in nb else "muted", width=style.VECTOR if i in nb else style.CTRL,
                      dash="solid" if i in nb else "dashed")
            c.point(POS[i], f"a_{i}", pos={1: "below left", 2: "below", 3: "below right"}[i], r=R)
        c.point(W, "w", pos="above", r=R)
        c.caption = "(" + "abc"[k] + ")"
