"""S4, Chapter 2, fig:s4-grp-opening. A sign shows the number of people in the city as 3040500, with no spaces.
Under it, Kim's copy puts a space after every three digits from the right, and names the groups: millions,
thousands, ones. Lan, Ben and Kim stand on the left.

Method: the digits come from str(3040500); groups() cuts them in threes from the right, and the code checks that the
groups give the number back and that each group but the first has three digits. Each digit is placed on a grid of
equal steps, with one extra step between groups.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_grp import LIGHT, child, groups  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 3040500
G = groups(N)
assert G == ["3", "040", "500"]
NAMES = ["millions", "thousands", "ones"]
STEP, GAP = 0.62, 0.55


@figure("s4-grp-opening", size=(FULL, 2.6), alt="Lan, Ben and Kim look at a sign with the number 3040500 written with no spaces. Under it the same number is written as 3 040 500, with the groups named millions, thousands and ones.")
def opening(c):
    kid(c)
    for i, name in enumerate(("Lan", "Ben", "Kim")):
        child(c, 0.5 + 1.05 * i, 0.3, name, s=1.45)
    x0, x1 = 3.6, 13.2
    c.rounded_rect(x0, 2.55, x1, 4.35, 0.2, color="ink", width=1.2, fill=LIGHT)
    c.segment((x0 + 1.0, 2.55), (x0 + 1.0, 1.9), color="ink", width=1.2)
    c.segment((x1 - 1.0, 2.55), (x1 - 1.0, 1.9), color="ink", width=1.2)
    s = str(N)
    w = STEP * len(s)
    xm = (x0 + x1) / 2
    for i, d in enumerate(s):
        c.label((xm - w / 2 + (i + 0.5) * STEP, 3.45), d, pos="center", size="Huge")
    # Kim's copy: the same digits with a gap between groups
    w2 = STEP * len(s) + GAP * (len(G) - 1)
    x = xm - w2 / 2
    for g, name in zip(G, NAMES):
        gx = x
        for d in g:
            c.label((x + 0.5 * STEP, 0.95), d, pos="center", size="Huge", color="accent")
            x += STEP
        c.brace((x - 0.04, 0.35), (gx + 0.04, 0.35), name, math=False, size="normalsize")
        x += GAP
