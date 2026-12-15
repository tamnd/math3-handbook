"""S4, Chapter 2, fig:s4-grp-split. How to cut 3040500 into groups, in three panels. (a) Count three digits from the
right and put a mark. (b) Count three more and put a second mark. (c) One digit is left: it is the millions group.

Method: the marks go where groups() cuts the digits; the code checks the groups (3, 040, 500) and that the panels
show one more cut each time.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_grp import groups  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 3040500
S = str(N)
G = groups(N)
assert G == ["3", "040", "500"]
STEP, GAP = 0.52, 0.42
CUTS = [[4], [1, 4], [1, 4]]        # a gap after these digit indexes (from the left)
assert all(i in (len(S) - 3, len(S) - 6) for cut in CUTS for i in cut)


def draw(c, cuts, counted):
    kid(c)
    x = 0.0
    xs = []
    for i, d in enumerate(S):
        if i in cuts:
            c.segment((x + GAP / 2, -0.5), (x + GAP / 2, 0.5), color="accent", width=1.4)
            x += GAP
        xs.append(x)
        c.label((x + STEP / 2, 0), d, pos="center", size="Huge")
        x += STEP
    for k, i in enumerate(counted):
        c.label((xs[i] + STEP / 2, -0.6), str(k + 1), pos="below", size="normalsize", color="accent", gap=1.0)
    c.path([(-0.1, -1.25), (x + 0.1, 0.95)], color=None)


@figure("s4-grp-split", size=(FULL, 1.25), panels=3, alt="The digits 3040500 in three steps. First a mark after three digits from the right, then a second mark after three more, so the number reads 3 040 500.")
def split(a, b, c):
    n = len(S)
    draw(a, [n - 3], [n - 1, n - 2, n - 3])
    a.caption = "three from the right"
    draw(b, [n - 6, n - 3], [n - 4, n - 5, n - 6])
    b.caption = "three more"
    draw(c, [n - 6, n - 3], [])
    c.caption = "one digit is left"
