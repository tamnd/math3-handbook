"""S4, Chapter 2, fig:s4-grp-expanded. Arrow cards for 3 040 500. (a) Three cards: 3 000 000, 40 000 and 500. (b) The
cards lie on each other, lined up on the right, so the small cards cover the zeros of the big card and the top shows
3 040 500.

Method: the cards are the nonzero parts of the expanded form, digit times place value, computed from the digits;
each digit sits in a fixed column, so the stacked cards line up. The code checks that the parts add to the number and
that the digit seen in each column of (b) is the digit of the number.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_grp import FILL, LIGHT, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 3040500
S = str(N)
PARTS = [int(d) * 10 ** (len(S) - 1 - i) for i, d in enumerate(S) if d != "0"]
assert PARTS == [3000000, 40000, 500] and sum(PARTS) == N
STEP, GAP, H = 0.5, 0.3, 0.85
FILLS = ["white", LIGHT, FILL]


def colx(i):
    """The x of the left edge of digit column i (from the left, 7 columns), with a gap between groups."""
    return i * STEP + GAP * ((i + 2) // 3)


def card(c, part, y, fill, show=None, size="Large"):
    """An arrow card for part, lined up on the right. show is the set of digit columns to write (all by default):
    in a stack, the digits under a smaller card are hidden."""
    s = str(part)
    first = len(S) - len(s)
    x0, x1 = colx(first) - 0.1, colx(len(S) - 1) + STEP + 0.1
    rect(c, x0, y, x1, y + H, fill=fill)
    c.polygon([(x1, y + H / 2 + 0.2), (x1 + 0.3, y + H / 2), (x1, y + H / 2 - 0.2)], color="ink", width=0.8,
              fill=fill)
    for k, d in enumerate(s):
        if show is None or first + k in show:
            c.label((colx(first + k) + STEP / 2, y + H / 2), d, pos="center", size=size)


@figure("s4-grp-expanded", size=(FULL, 2.3), panels=2, ratios=(1, 1), alt="Three arrow cards, 3 000 000, 40 000 and 500, first apart and then on top of each other, so that together they show 3 040 500.")
def expanded(a, b):
    kid(a)
    kid(b)
    for k, p in enumerate(PARTS):
        card(a, p, -k * (H + 0.25), FILLS[k])
    a.caption = "three cards"
    seen = list(" " * len(S))
    for k, p in enumerate(PARTS):
        first = len(S) - len(str(p))
        nxt = len(S) - len(str(PARTS[k + 1])) if k + 1 < len(PARTS) else len(S)
        show = set(range(first, nxt))
        card(b, p, -1.0, FILLS[k], show=show)
        for i in show:
            seen[i] = S[i]
    assert "".join(seen) == S
    b.path([(-0.2, -2.6), (4.5, 0.1)], color=None)
    b.caption = "the cards on each other"
