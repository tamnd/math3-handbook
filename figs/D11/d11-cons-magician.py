"""D11, Chapter 11, fig:cons-magician. The two kinds of good placement in IMO 2000, Problem 4.

Left: the cards 1 to 15 placed by their remainder mod 3 (three kinds of dot). A card from the box of remainder r
and a card from the box of remainder s add up to a number with remainder r + s mod 3, and the three pairs of boxes
give the three different remainders. Right: the placement {1}, {2, ..., 99}, {100}. The sums from the three pairs
of boxes fill three intervals that do not meet: 3 to 100, then 101, then 102 to 199. The method: the program checks
both placements of the cards 1 to 100 against the rule by listing all sums, and counts the good placements of n
cards for n = 4, ..., 10 by trying all of them (12 each time).
"""

import itertools

from mhb.figlib import FULL, figure


def good(boxes):
    if any(not b for b in boxes):
        return False
    sums = [{x + y for x in boxes[i] for y in boxes[j]} for i, j in ((1, 2), (0, 2), (0, 1))]
    return all(sums[i].isdisjoint(sums[j]) for i in range(3) for j in range(i + 1, 3))


N = 100
MOD3 = [[c for c in range(1, N + 1) if c % 3 == r] for r in range(3)]
ENDS = [[1], list(range(2, N)), [N]]
assert good(MOD3) and good(ENDS)
for n in range(4, 11):
    count = 0
    for a in itertools.product(range(3), repeat=n):
        count += good([[c + 1 for c in range(n) if a[c] == b] for b in range(3)])
    assert count == 12, (n, count)

S12 = sorted({x + y for x in ENDS[0] for y in ENDS[1]})
S13 = sorted({x + y for x in ENDS[0] for y in ENDS[2]})
S23 = sorted({x + y for x in ENDS[1] for y in ENDS[2]})
assert S12 == list(range(3, 101)) and S13 == [101] and S23 == list(range(102, 200))

CARDS = 15
MARK = ["series1", "series2", "series3"]

ALT = ("Left: the numbers 1 to 15 in a row, each with a dot of one of three kinds that repeat in the order of the "
       "remainders 1, 2, 0. Right: a number line from 0 to 200 with three marked pieces: from 3 to 100 for the first "
       "and second box, the single point 101 for the first and third box, and from 102 to 199 for the second and "
       "third box.")


@figure("d11-cons-magician", size=(FULL, 1.3), panels=2, alt=ALT, ratios=(1.0, 1.0), share=False)
def magician(left, right):
    for c in range(1, CARDS + 1):
        x = (c - 1) * 0.4
        left.point((x, 0.0), r=2.6, color=MARK[c % 3], hollow=c % 3 == 1)
        left.label((x, 0.0), str(c), pos="below", size="scriptsize")
    s = 0.03
    right.segment((0, 0), (200 * s, 0), color="muted", width=0.5)
    for t in (0, 100, 200):
        right.tick((t * s, 0))
        right.label((t * s, 0), str(t), pos="below", size="scriptsize")
    for lo, hi, name, y in ((3, 100, r"\{1\} + B", 0.25), (101, 101, r"1 + 100", 0.8), (102, 199, r"B + \{100\}", 0.5)):
        right.segment((lo * s, y), (hi * s, y), color="ink", width=1.6)
        right.point((lo * s, y), r=1.4)
        right.point((hi * s, y), r=1.4)
        right.label(((lo + hi) / 2 * s, y), name, pos="above", size="scriptsize")
