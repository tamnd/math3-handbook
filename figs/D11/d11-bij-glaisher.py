"""D11, Chapter 7, fig:bij-glaisher. Glaisher's map from odd parts to distinct parts, for a partition of 20.

Left: the partition 5 + 3 + 3 + 3 + 1 + 1 + 1 + 1 + 1 + 1 of 20 into odd parts, a row of cells for each part. The part
5 occurs once, 3 occurs three times and 1 occurs six times. Right: write each multiplicity in base 2, 1 = 1,
3 = 1 + 2, 6 = 2 + 4, and merge each group of equal parts: the image 6 + 5 + 4 + 3 + 2 has distinct parts. A colour
for each part size shows where the cells go. The method: the program applies the map and its inverse (split each part
into its largest odd divisor times a power of 2), checks that the image has distinct parts with the same sum, and
that the inverse gives the partition back.
"""

from collections import Counter

from mhb.figlib import FULL, figure, tint

ODD = [5, 3, 3, 3, 1, 1, 1, 1, 1, 1]
assert sum(ODD) == 20 and all(p % 2 for p in ODD)


def glaisher(parts):
    out = []
    for p, m in Counter(parts).items():
        b = 0
        while m:
            if m & 1:
                out.append((p << b, p))
            m >>= 1
            b += 1
    return sorted(out, reverse=True)


def inverse(parts):
    out = []
    for q in parts:
        b = q & -q
        out += [q // b] * b
    return sorted(out, reverse=True)


IMG = glaisher(ODD)
DIST = [q for q, _ in IMG]
assert DIST == [6, 5, 4, 3, 2] and len(set(DIST)) == len(DIST) and sum(DIST) == 20
assert inverse(DIST) == ODD

COL = {5: tint("series2", 0.35), 3: tint("series1", 0.75), 1: tint("ink", 0.8)}
ALT = ("Left: ten rows of cells, of lengths 5, 3, 3, 3, 1, 1, 1, 1, 1, 1, with a colour for each length. Right: "
       "five rows of lengths 6, 5, 4, 3, 2. The rows 4 and 2 are made of ones, the rows 6 and 3 of threes, and the "
       "row 5 is the single five. Thin lines inside a row show the parts that were merged.")
S = 0.22


@figure("d11-bij-glaisher", size=(FULL, 2.6), panels=2, alt=ALT)
def glaisher_fig(left, right):
    def row(c, y, p, copies):
        x = 0.0
        for _ in range(copies):
            for _ in range(p):
                c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color=tint("ink", 0.5), width=0.3,
                          fill=COL[p])
                x += S
            c.segment((x, y - 0.02), (x, y + S + 0.02), color="ink", width=1.0)
    for i, p in enumerate(ODD):
        row(left, -i * S, p, 1)
    left.label((1.4, 0.5 * S), r"5", pos="right", size="scriptsize")
    left.label((1.4, -2 * S + 0.5 * S), r"3 \text{ three times}", pos="right", size="scriptsize")
    left.label((1.4, -6.5 * S + 0.5 * S), r"1 \text{ six times}", pos="right", size="scriptsize")
    for i, (q, p) in enumerate(IMG):
        row(right, -i * 2 * S, p, q // p)
        right.label((q * S + 0.12, -i * 2 * S + S / 2), f"{q} = {q // p} \\cdot {p}", pos="right", size="scriptsize")
