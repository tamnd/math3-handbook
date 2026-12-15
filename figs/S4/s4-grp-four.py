"""S4, Chapter 2, fig:s4-grp-four. The number 3 040 500 cut in two ways. Top: groups of three from the right, as in
English and Vietnamese: 3 million, 40 thousand, 500. Bottom: groups of four from the right, as in Chinese and
Japanese: 304 wan (万), 500, where one wan is 10 000.

Method: groups() and groups4() cut the same digits; the code checks 3 x 1 000 000 + 40 x 1000 + 500 and
304 x 10 000 + 500, both equal to the number.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_grp import FILL, LIGHT, cjk, groups, groups4, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 3040500
G3, G4 = groups(N), groups4(N)
assert G3 == ["3", "040", "500"] and G4 == ["304", "0500"]
assert 3 * 10 ** 6 + 40 * 1000 + 500 == N and 304 * 10 ** 4 + 500 == N
STEP, GAP, H = 0.6, 0.55, 0.8
ROWS = [(1.3, "groups of 3", G3, ["million", "thousand", "ones"], [FILL, LIGHT, "white"]),
        (-0.7, "groups of 4", G4, [cjk("万") + " (wan)", "ones"], [FILL, "white"])]


@figure("s4-grp-four", size=(FULL, 2.0), alt="The number 3 040 500 twice. In the top row its digits are in groups of three: 3, 040 and 500, named million, thousand and ones. In the bottom row they are in groups of four: 304 and 0500, with the sign wan for ten thousand under 304.")
def four(c):
    kid(c)
    x0 = 3.4
    ends = []
    for y, title, gs, names, fills in ROWS:
        c.text((0, y), title, pos="right", size="large")
        x = x0
        for g, name, f in zip(gs, names, fills):
            gx = x
            rect(c, gx - 0.08, y - H / 2, gx + len(g) * STEP + 0.08, y + H / 2, fill=f)
            for d in g:
                c.label((x + STEP / 2, y), d, pos="center", size="Huge")
                x += STEP
            c.text(((gx + x) / 2, y - H / 2 - 0.12), name, pos="below", size="large", color="accent")
            x += GAP
        ends.append(x - GAP)
    # the digits of both rows end at the same place
    assert abs((ends[0] - x0 - GAP * 2) - (ends[1] - x0 - GAP)) < 1e-9
