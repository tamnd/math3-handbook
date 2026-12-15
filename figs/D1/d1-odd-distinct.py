"""D1, Chapter 7, fig:gf-glaisher. Glaisher's bijection on the partition 5 + 3 + 3 + 1 + 1 + 1 + 1 of 15.

Each odd part m that occurs r times is merged into the parts m 2^j, one for each 1 in the binary form of r. Here 5
occurs once, 3 twice and 1 four times, so the parts become 5, 6 and 4. The method: the program applies the map and
its inverse (split each distinct part as m 2^j with m odd into 2^j copies of m) to all partitions of n into odd parts
for n <= 30, checks that the images are partitions into distinct parts, and that the two maps undo each other.
"""

from collections import Counter

from mhb.figlib import WIDE, figure, style, tint


def parts(n, most=None):
    most = n if most is None else most
    if n == 0:
        return [()]
    return [(k,) + q for k in range(min(n, most), 0, -1) for q in parts(n - k, k)]


def glaisher(q):
    out = []
    for m, r in Counter(q).items():
        j = 0
        while r:
            if r & 1:
                out.append(m << j)
            r >>= 1
            j += 1
    return tuple(sorted(out, reverse=True))


def back(q):
    out = []
    for d in q:
        j = 0
        while d % 2 == 0:
            d //= 2
            j += 1
        out += [d] * (1 << j)
    return tuple(sorted(out, reverse=True))


for n in range(31):
    for q in parts(n):
        if all(k % 2 for k in q):
            g = glaisher(q)
            assert len(set(g)) == len(g) and sum(g) == n and back(g) == q
        if len(set(q)) == len(q):
            assert all(k % 2 for k in back(q)) and glaisher(back(q)) == q

ODD = (5, 3, 3, 1, 1, 1, 1)
assert glaisher(ODD) == (6, 5, 4)

S = 0.2
ALT = ("Left: seven bars of cells for the parts 5, 3, 3, 1, 1, 1 and 1, in three groups by their length. Right: "
       "three bars of 5, 6 and 4 cells, where the two bars of 3 are joined into one bar of 6 and the four bars of 1 "
       "into one bar of 4. Arrows go from each group to its bar.")

GROUPS = [(5, 1), (3, 2), (1, 4)]
SHADE = {5: 0.55, 3: 0.72, 1: 0.86}


def bar(c, x, y, k, m):
    for j in range(k):
        c.polygon([(x + j * S, y), (x + (j + 1) * S, y), (x + (j + 1) * S, y + S), (x + j * S, y + S)],
                  color="ink", width=style.CTRL, fill=tint("accent", SHADE[m]))


@figure("d1-odd-distinct", size=(WIDE, 2.0), alt=ALT)
def odd_distinct(c):
    y = 0.0
    for m, r in GROUPS:
        top = y
        for _ in range(r):
            bar(c, 0, y, m, m)
            y -= S + 0.05
        mid = top + S / 2 - (r - 1) * (S + 0.05) / 2
        c.arrow((5 * S + 0.25, mid), (5 * S + 1.05, mid), color="muted", width=style.CTRL)
        bar(c, 5 * S + 1.2, mid - S / 2, m * r, m)
        c.label((5 * S + 1.2 + m * r * S + 0.1, mid), rf"{m} \cdot {r} = {m * r}", pos="right", size="footnotesize")
        y -= 0.12
    c.text((2.5 * S, 0.42), "odd parts", pos="center", size="footnotesize")
    c.text((5 * S + 1.2 + 3 * S, 0.42), "distinct parts", pos="center", size="footnotesize")
