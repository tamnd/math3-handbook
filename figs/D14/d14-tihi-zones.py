"""D14, Chapter 1, fig:tihi-zones. One track of the simulation with zones after round 3 and after round 4.

The head of M goes right in each step. The program carries out the rounds with the cells of the tape of M as symbols, and
checks which blocks of round 3 are in the new blocks of round 4.
"""

from mhb.figlib import FULL, figure, tint

ZONES = 3


def start():
    """The full blocks of each zone, from cell 0 outward. A block is the list of the cells of M that it holds."""
    side, x = [], 1
    for i in range(ZONES):
        side.append([list(range(x + b * 2**i, x + (b + 1) * 2**i)) for b in range(3)])
        x += 3 * 2**i
    return [[[-y for y in b] for b in z] for z in side], 0, side


def check(left, center, right):
    """Properties 1 and 2 of the text."""
    assert all(len(a) + len(b) == 6 for a, b in zip(left, right))
    assert [y for z in left for b in z for y in b] == [center - 1 - k for k in range(21 + center)]
    assert [y for z in right for b in z for y in b] == [center + 1 + k for k in range(21 - center)]
    assert all(len(b) == 2**i for side in (left, right) for i, z in enumerate(side) for b in z)


def round_right(state, t):
    """Round t, in which the head goes right."""
    left, center, right = state
    left = [[[center]] + left[0]] + left[1:]
    (center,), right = right[0][0], [right[0][1:]] + right[1:]
    i = 0
    while t % 2**(i + 1) == 0:
        e = len(left[i]) - 3
        if e >= 2:
            left[i], out = left[i][:-2], left[i][-2] + left[i][-1]
            left[i + 1] = [out] + left[i + 1]
            block, right[i + 1] = right[i + 1][0], right[i + 1][1:]
            right[i] = right[i] + [block[:2**i], block[2**i:]]
        i += 1
    check(left, center, right)
    return left, center, right


STATE = start()
check(*STATE)
AFTER = [STATE]
for t in range(1, 5):
    lft, mid0, rgt = AFTER[-1]
    AFTER.append(round_right((list(lft), mid0, list(rgt)), t))
THREE, FOUR = AFTER[3], AFTER[4]
assert [len(z) for z in THREE[0]] == [4, 4, 3] and [len(z) for z in FOUR[0]] == [3, 3, 4]
assert [len(z) for z in THREE[2]] == [2, 2, 3] and [len(z) for z in FOUR[2]] == [3, 3, 2]
# The two outer full blocks of the left zone 1 become the inner block of the zone 2.
assert THREE[0][1][2] + THREE[0][1][3] == FOUR[0][2][0]
# The inner block of the right zone 2 becomes the two outer full blocks of the right zone 1.
assert THREE[2][2][0] == FOUR[2][1][1] + FOUR[2][1][2]
MARK = [{("L", 1, 2), ("L", 1, 3), ("R", 2, 0)}, {("L", 2, 0), ("R", 1, 1), ("R", 1, 2)}]


def span(i, b):
    """The left and the right end of the block b of the right zone i, on the axis of the cells."""
    x = 6 * (2**i - 1) + 1 + b * 2**i
    return x - 0.5, x + 2**i - 0.5


assert span(ZONES - 1, 5)[1] == 6 * (2**ZONES - 1) + 0.5 == 42.5

ALT = ("Two rows of cells, one above the other, with cell 0 in the middle of each row. On both sides of it follow "
       "zone 0 with six blocks of one cell, zone 1 with six blocks of two cells, and zone 2 with six blocks of four "
       "cells. Shaded blocks are full and white blocks are empty, and in each zone the full blocks are nearest to "
       "cell 0. In the upper row, after round 3, zones 0 and 1 have four full blocks on the left and two on the "
       "right, and zone 2 has three on each side. In the lower row, after round 4, zones 0 and 1 have three on each "
       "side, and zone 2 has four on the left and two on the right. In a darker shade: on the left two blocks of "
       "zone 1 above and one block of zone 2 below, and on the right one block of zone 2 above and two blocks of "
       "zone 1 below. Arrows join them.")


@figure("d14-tihi-zones", size=(FULL, 1.75), aspect="auto", alt=ALT)
def zones(c):
    ys = (5.0, 0.0)
    for y, (left, _, right), mark, name in zip(ys, (THREE, FOUR), MARK, ("after round 3", "after round 4")):
        for sign, side, key in ((-1, left, "L"), (1, right, "R")):
            for i in range(ZONES):
                for b in range(6):
                    x0, x1 = (sign * v for v in span(i, b))
                    full = b < len(side[i])
                    fill = tint("accent", 0.35) if (key, i, b) in mark else tint("ink", 0.75) if full else "white"
                    assert full or (key, i, b) not in mark
                    c.polygon([(x0, y), (x1, y), (x1, y + 1.5), (x0, y + 1.5)], fill=fill, color="ink", width=0.35)
        for i in range(ZONES + 1):   # thicker lines between the zones
            for sign in (-1, 1):
                x = sign * (6 * (2**i - 1) + 0.5)
                c.segment((x, y - 0.25), (x, y + 1.75), width=1.0)
        c.text((-42.5, y + 1.85), name, pos="above right", size="footnotesize")
        if y > 0:   # below the lower row are the names of the zones
            c.label((0, y - 0.35), "0", pos="below", size="footnotesize")
    for sign in (-1, 1):
        for i in range(ZONES):
            x = sign * (span(i, 0)[0] + span(i, 5)[1]) / 2
            c.text((x, -0.4), f"zone {i}", pos="below", size="footnotesize")

    def mid(sign, i, b0, b1):
        return sign * (span(i, b0)[0] + span(i, b1)[1]) / 2
    c.arrow((mid(-1, 1, 2, 3), ys[0] - 0.3), (mid(-1, 2, 0, 0), ys[1] + 1.9), color="accent", width=0.8)
    c.arrow((mid(1, 2, 0, 0), ys[0] - 0.3), (mid(1, 1, 1, 2), ys[1] + 1.9), color="accent", width=0.8)
