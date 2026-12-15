"""D1, Chapter 5, fig:ie-surjections. The six ways to split the balls 1, 2, 3, 4 into three nonempty groups.

Each row is one split, drawn as three boxes; one box holds two balls and the others one each. Each split gives
3! = 6 surjections from the four balls onto the boxes a, b, c, one for each way to name the boxes, so there are
6 * 6 = 36 surjections, as the formula 3^4 - 3 * 2^4 + 3 * 1^4 = 36 says. The method: the program lists all 81
functions from [4] to {a, b, c}, keeps the onto ones, groups them by the split of [4] they make, and checks that
there are 6 groups of 6.
"""

from collections import Counter
from itertools import product

from mhb.figlib import WIDE, figure, style, tint

ONTO = [f for f in product("abc", repeat=4) if set(f) == set("abc")]
assert len(ONTO) == 36 == 3 ** 4 - 3 * 2 ** 4 + 3 * 1 ** 4


def split(f):
    blocks = {}
    for ball, box in enumerate(f, start=1):
        blocks.setdefault(box, []).append(ball)
    return tuple(sorted(tuple(b) for b in blocks.values()))


GROUPS = Counter(split(f) for f in ONTO)
assert len(GROUPS) == 6 and set(GROUPS.values()) == {6}
SPLITS = sorted(GROUPS, key=lambda s: [b for blk in s for b in blk])
SPLITS = sorted(GROUPS)
assert SPLITS[0] == ((1,), (2,), (3, 4))

BW, BH, GAP = 0.5, 0.32, 0.12

ALT = ("Six rows of three boxes in two columns. The boxes hold 12, 3, 4; 13, 2, 4; 14, 2, 3; 1, 23, 4; 1, 24, 3; "
       "and 1, 2, 34. Each row is one way to split four balls into three nonempty groups.")


@figure("d1-surjection-boxes", size=(WIDE, 1.55), alt=ALT)
def boxes(c):
    order = sorted(SPLITS, key=lambda s: [sorted(s, key=len, reverse=True)[0]])
    for k, s in enumerate(order):
        col, row = divmod(k, 3)
        x0, y0 = col * 2.3, -row * (BH + 0.14)
        blocks = sorted(s, key=lambda b: b[0])
        for i, b in enumerate(blocks):
            x = x0 + i * (BW + GAP)
            c.rounded_rect(x, y0, x + BW, y0 + BH, 0.04, color="ink", width=style.CTRL,
                           fill=tint("accent", 0.6 if len(b) == 2 else 0.85))
            c.label((x + BW / 2, y0 + BH / 2), " ".join(map(str, b)), pos="center", size="footnotesize")
